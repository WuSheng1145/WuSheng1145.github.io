from pathlib import Path

manager = Path("src/cManager.js")
model = Path("src/cModel.js")

s = manager.read_text()
old = "      this.models[i].setRandomExpression();"
new = """      // Split head taps evenly between an expression and a voiced head motion.
      if (Math.random() >= 0.5) {
        this.models[i].startRandomMotion(cDefine.MOTION_GROUP_FLICK_HEAD,
          cDefine.PRIORITY_NORMAL);
      } else {
        this.models[i].setRandomExpression();
      }"""
if old not in s: raise SystemExit("cManager.js head-tap insertion point not found")
manager.write_text(s.replace(old, new, 1))

s = model.read_text()
old = "    this.tmpMatrix = [];"
if old not in s: raise SystemExit("cModel.js constructor insertion point not found")
s = s.replace(old, old + """
    this.audioObj = {};
    this.audioPromises = {};
    this.audioContext = null;
    this.audioBuffers = {};""", 1)

old = """                        thisRef.preloadMotionGroup(cDefine.MOTION_GROUP_IDLE);
                        thisRef.mainMotionManager.stopAllMotions();"""
new = """                        thisRef.preloadMotionGroup(cDefine.MOTION_GROUP_IDLE);
                        // Finish audio warm-up before exposing the model to clicks.
                        Promise.all([
                            thisRef.preloadMP3Group(cDefine.MOTION_GROUP_FLICK_HEAD),
                            thisRef.preloadMP3Group(cDefine.MOTION_GROUP_TAP_BODY)
                        ]).catch(function(error) {
                            console.warn("Live2D audio warm-up incomplete:", error);
                        }).then(function() {
                            thisRef.mainMotionManager.stopAllMotions();
                            thisRef.setUpdating(false);
                            thisRef.setInitialized(true);
                            if (typeof callback == "function") callback();
                        });"""
if old not in s: raise SystemExit("cModel.js preload insertion point not found")
s = s.replace(old, new, 1)

methods = '''
cModel.prototype.getAudioContext = function()
{
    if (!this.audioContext) {
        var AudioContextClass = window.AudioContext || window.webkitAudioContext;
        if (AudioContextClass) this.audioContext = new AudioContextClass();
    }
    return this.audioContext;
};

cModel.prototype.preloadMP3 = function(url)
{
    if (this.audioPromises[url]) return this.audioPromises[url];
    var thisRef = this;
    this.audioPromises[url] = new Promise(function(resolve, reject) {
        var xhr = new XMLHttpRequest();
        xhr.open('GET', url, true);
        xhr.responseType = 'arraybuffer';
        xhr.onload = function() {
            if (!(xhr.status >= 200 && xhr.status < 300 && xhr.response)) {
                reject(new Error('Audio preload failed: ' + url));
                return;
            }
            var context = thisRef.getAudioContext();
            if (!context) { thisRef.audioObj[url] = xhr.response; resolve(null); return; }
            context.decodeAudioData(xhr.response.slice(0), function(buffer) {
                thisRef.audioBuffers[url] = buffer;
                resolve(buffer);
            }, reject);
        };
        xhr.onerror = function() { reject(new Error('Audio preload network error: ' + url)); };
        xhr.send();
    });
    this.audioPromises[url].catch(function(error) { console.warn(error); });
    return this.audioPromises[url];
};

cModel.prototype.preloadMP3Group = function(name)
{
    var pending = [];
    for (var i = 0; i < this.modelSetting.getMotionNum(name); i++) {
        var sound = this.modelSetting.getMotionSound(name, i);
        if (sound) pending.push(this.preloadMP3(this.modelHomeDir + sound));
    }
    return Promise.all(pending);
};

cModel.prototype.playMotionSound = function(url, onStarted)
{
    var context = this.getAudioContext();
    var buffer = this.audioBuffers[url];
    if (!context || !buffer) {
        console.warn('Decoded Live2D audio unavailable:', url);
        if (onStarted) onStarted();
        return;
    }
    var start = function() {
        var source = context.createBufferSource();
        source.buffer = buffer;
        source.connect(context.destination);
        source.start(0);
        // Web Audio schedules sound immediately, but it reaches the speakers
        // after the device output latency. Delay the visual motion by that
        // same latency so the mouth animation does not lead the audible voice.
        var outputDelay = Math.max(0,
            (context.outputLatency || context.baseLatency || 0) * 1000);
        if (onStarted) {
            if (outputDelay > 1) setTimeout(onStarted, outputDelay);
            else onStarted();
        }
    };
    if (context.state === 'suspended') {
        context.resume().then(start).catch(function(error) {
            console.warn('Live2D AudioContext resume failed:', error);
            if (onStarted) onStarted();
        });
    } else { start(); }
};

'''
anchor = "cModel.prototype.update = function()"
if anchor not in s: raise SystemExit("cModel.js method insertion point not found")
s = s.replace(anchor, methods + anchor, 1)

old = '''        var snd = document.createElement("audio");
        snd.src = this.modelHomeDir + soundName;

        if (cDefine.DEBUG_LOG)
            console.log("Start sound : " + soundName);

        snd.play();
        this.mainMotionManager.startMotionPrio(motion, priority);'''
new = '''        var soundUrl = this.modelHomeDir + soundName;
        var thisRef = this;

        if (cDefine.DEBUG_LOG)
            console.log("Start sound : " + soundName);

        this.loadMotion(name, this.modelHomeDir + motionName, function(freshMotion) {
            thisRef.playMotionSound(soundUrl, function() {
                thisRef.mainMotionManager.startMotionPrio(freshMotion, priority);
            });
        });'''
if old not in s: raise SystemExit("cModel.js voiced motion block not found")
model.write_text(s.replace(old, new, 1))
print("Patched cManager.js and cModel.js; interaction audio warm-up is awaited")
