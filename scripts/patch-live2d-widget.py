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
    this.audioElements = {};""", 1)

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
cModel.prototype.preloadMP3 = function(url)
{
    if (this.audioPromises[url]) return this.audioPromises[url];
    var thisRef = this;
    this.audioPromises[url] = new Promise(function(resolve, reject) {
        var xhr = new XMLHttpRequest();
        xhr.open("GET", url, true);
        xhr.responseType = "arraybuffer";
        xhr.onload = function() {
            if (xhr.status >= 200 && xhr.status < 300 && xhr.response) {
                thisRef.audioObj[url] = xhr.response;
                resolve(xhr.response);
            } else {
                reject(new Error("Audio preload failed: " + url + " (" + xhr.status + ")"));
            }
        };
        xhr.onerror = function() {
            reject(new Error("Audio preload network error: " + url));
        };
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

cModel.prototype.playMotionSound = function(url)
{
    var buffer = this.audioObj[url];
    var audio = this.audioElements[url];
    if (!audio) {
        audio = document.createElement("audio");
        audio.preload = "auto";
        this.audioElements[url] = audio;
    }
    if (buffer) {
        if (!audio._live2dObjectUrl) {
            audio._live2dObjectUrl = URL.createObjectURL(
                new Blob([buffer], { type: "audio/mpeg" })
            );
        }
        audio.src = audio._live2dObjectUrl;
    } else {
        audio.src = url;
    }
    try { audio.pause(); audio.currentTime = 0; } catch (e) {}
    var playResult = audio.play();
    if (playResult && playResult.catch) {
        playResult.catch(function(error) {
            console.warn("Live2D audio playback was blocked:", error);
        });
    }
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
            thisRef.playMotionSound(soundUrl);
            thisRef.mainMotionManager.startMotionPrio(freshMotion, priority);
        });'''
if old not in s: raise SystemExit("cModel.js voiced motion block not found")
model.write_text(s.replace(old, new, 1))
print("Patched cManager.js and cModel.js; interaction audio warm-up is awaited")
