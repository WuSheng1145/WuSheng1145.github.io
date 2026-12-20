from pathlib import Path
import re

root = Path("/tmp/live2d-widget/src")

manager_path = root / "cManager.js"
manager = manager_path.read_text()
start = manager.index("cManager.prototype.tapEvent = function (x, y) {")
end = manager.index("\n};", start) + 3
manager = manager[:start] + """cManager.prototype.tapEvent = function (x, y) {
  if (cDefine.DEBUG_LOG)
    console.log("tapEvent view x:" + x + " y:" + y);

  for (var i = 0; i < this.models.length; i++) {
    if (this.models[i].hitTest(cDefine.HIT_AREA_HEAD, x, y)) {
      this.eventemitter.emit('tapface');
      if (cDefine.DEBUG_LOG) console.log("Tap face.");
      if (Math.random() > 0.5) {
        this.models[i].startRandomMotion(cDefine.MOTION_GROUP_FLICK_HEAD,
          cDefine.PRIORITY_NORMAL);
      } else {
        this.models[i].setRandomExpression();
      }
    } else if (this.models[i].hitTest(cDefine.HIT_AREA_BODY, x, y)) {
      this.eventemitter.emit('tapbody');
      if (cDefine.DEBUG_LOG) console.log("Tap body. models[" + i + "]");
      this.models[i].startRandomMotion(cDefine.MOTION_GROUP_TAP_BODY,
        cDefine.PRIORITY_NORMAL);
    }
  }
  return true;
};""" + manager[end:]
manager_path.write_text(manager)

model_path = root / "cModel.js"
model = model_path.read_text()
model = model.replace(
    '    this.tmpMatrix = [];',
    '    this.tmpMatrix = [];\n    this.audioObj = {};',
    1
)
model = model.replace(
    '                        thisRef.preloadMotionGroup(cDefine.MOTION_GROUP_IDLE);',
    '                        thisRef.preloadMotionGroup(cDefine.MOTION_GROUP_IDLE);\n'
    '                        thisRef.preloadMP3Group(cDefine.MOTION_GROUP_FLICK_HEAD);\n'
    '                        thisRef.preloadMP3Group(cDefine.MOTION_GROUP_TAP_BODY);',
    1
)
insert = """
cModel.prototype.preloadMP3 = function(url) {
    var request = new XMLHttpRequest();
    request.open("GET", url, true);
    request.responseType = "arraybuffer";
    request.onload = () => {
        if (request.status === 200) {
            this.audioObj[url] = request.response;
        } else {
            console.error("Failed to preload MP3 file. Status:", request.status, url);
        }
    };
    request.onerror = function() {
        console.error("An error occurred while preloading MP3 file:", url);
    };
    request.send();
};

cModel.prototype.preloadMP3Group = function(name) {
    for (var i = 0; i < this.modelSetting.getMotionNum(name); i++) {
        var sound = this.modelSetting.getMotionSound(name, i);
        if (sound) this.preloadMP3(this.modelHomeDir + sound);
    }
};

"""
anchor = "cModel.prototype.update = function()"
if "cModel.prototype.preloadMP3Group" not in model:
    model = model.replace(anchor, insert + anchor, 1)

pattern = re.compile(
    r'cModel\.prototype\.setFadeInFadeOut = function\(name, no, priority, motion\)\s*\{.*?\n\};',
    re.S
)
replacement = """cModel.prototype.setFadeInFadeOut = function(name, no, priority, motion)
{
    var motionName = this.modelSetting.getMotionFile(name, no);
    var soundName = this.modelSetting.getMotionSound(name, no);

    if (cDefine.DEBUG_LOG)
        console.log("Start motion : " + motionName);

    if (!soundName) {
        motion.setFadeIn(this.modelSetting.getMotionFadeIn(name, no));
        motion.setFadeOut(this.modelSetting.getMotionFadeOut(name, no));
        this.mainMotionManager.startMotionPrio(motion, priority);
        return;
    }

    var soundUrl = this.modelHomeDir + soundName;
    var snd = document.createElement("audio");
    var audioData = this.audioObj[soundUrl];
    var objectUrl = null;

    if (audioData) {
        objectUrl = URL.createObjectURL(new Blob([audioData], { type: "audio/mpeg" }));
        snd.src = objectUrl;
        snd.onended = function() {
            URL.revokeObjectURL(objectUrl);
        };
    } else {
        snd.src = soundUrl;
    }

    if (cDefine.DEBUG_LOG)
        console.log("Start sound : " + soundName);

    var playback = snd.play();
    if (playback && typeof playback.catch === "function") {
        playback.catch(function(error) {
            console.warn("Shizuku audio playback failed:", error);
            if (objectUrl) URL.revokeObjectURL(objectUrl);
        });
    }

    // Recreate the selected motion for every trigger. The upstream cache is keyed
    // by group name, so otherwise a group with several files can replay one motion.
    this.loadMotion(name, this.modelHomeDir + motionName, (freshMotion) => {
        freshMotion.setFadeIn(this.modelSetting.getMotionFadeIn(name, no));
        freshMotion.setFadeOut(this.modelSetting.getMotionFadeOut(name, no));
        this.mainMotionManager.startMotionPrio(freshMotion, priority);
    });
};"""
model, count = pattern.subn(replacement, model, count=1)
if count != 1:
    raise SystemExit("Could not locate setFadeInFadeOut() for safe patching")
if "this.audioObj = {};" not in model or "preloadMP3Group" not in model:
    raise SystemExit("Audio preload patch did not apply")
model_path.write_text(model)
print("Patched cManager.js and cModel.js")
