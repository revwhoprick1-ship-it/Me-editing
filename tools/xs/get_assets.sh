#!/bin/bash
# Download every VVER2 asset that is not in git (SFX, meme overlays, fire overlay, songs) from its original source.
# usage: bash tools/xs/get_assets.sh        (needs: gdown, curl, ffmpeg)
# Already in git: fonts (public/fonts), Apple emoji PNGs (public/xs/emoji), models (models/*.onnx).
set -e; cd "$(dirname "$0")/../.."
UA="Mozilla/5.0"
mkdir -p public/xs/sfx public/xs/sfx/mi public/xs/meme footage/xstariix/songs
get() { [ -s "$2" ] || curl -sSfL -m 120 -A "$UA" -o "$2" "$1" || echo "  ! failed: $1"; }

# 1) EDITING RESOURCES Google Drive folder (songs, SFX, meme images, overlays) -> public/resources/
[ -d "public/resources/EDITING RESOURCES" ] || bash tools/get_resources.sh
R="public/resources/EDITING RESOURCES"
cp_r() { [ -s "$2" ] || cp "$R/$1" "$2" || echo "  ! missing in resources: $1"; }

# 2) SFX
#    from EDITING RESOURCES
cp_r "anime-wow-sound-effect.mp3"          public/xs/sfx/animewow.mp3
cp_r "studio-audience-awwww-sound-fx.mp3"  public/xs/sfx/aww.mp3
cp_r "camera flash.mp3"                    public/xs/sfx/camflash.mp3
cp_r "ceeday-huh-sound-effect (1).mp3"     public/xs/sfx/huh.mp3
cp_r "loading-meme.mp3"                    public/xs/sfx/loading.mp3
cp_r "mogged bp sfx.mp3"                   public/xs/sfx/mogged.mp3
cp_r "riser sfx.mp3"                       public/xs/sfx/riser.mp3
cp_r "Riser - Sound Effect (Free).mp3"     public/xs/sfx/riser2.mp3
cp_r "shock sfx.mp3"                       public/xs/sfx/shock.mp3
cp_r "swoosh-sound-effects (1).mp3"        public/xs/sfx/swoosh.mp3
#    from Mixkit (free license)
get https://assets.mixkit.co/active_storage/sfx/1341/1341-preview.mp3 public/xs/sfx/fire_whoosh.mp3
get https://assets.mixkit.co/active_storage/sfx/1714/1714-preview.mp3 public/xs/sfx/whoosh.mp3
get https://assets.mixkit.co/active_storage/sfx/271/271-preview.mp3   public/xs/sfx/ding.mp3
get https://assets.mixkit.co/active_storage/sfx/833/833-preview.mp3   public/xs/sfx/impact.mp3
#    from Myinstants (canonical public/xs/sfx/mi/ kit — SFX: myinstants.com only, never generated)
MI=https://www.myinstants.com/media/sounds
get $MI/sub-drop-808.mp3                   public/xs/sfx/mi/sub_drop.mp3
get $MI/whoosh-clean.mp3                   public/xs/sfx/mi/whoosh_fast.mp3
get $MI/whoosh-1.mp3                       public/xs/sfx/mi/whoosh_deep.mp3
get $MI/swoosh-sound-effects.mp3           public/xs/sfx/mi/swoosh.mp3
get $MI/camera-flash-sound-effect.mp3      public/xs/sfx/mi/camera_flash.mp3
get $MI/ding-sound-effect_2.mp3            public/xs/sfx/mi/ding.mp3
get $MI/service-bell-scr.mp3               public/xs/sfx/mi/bell.mp3
get $MI/sparkle-sound-effect.mp3           public/xs/sfx/mi/chime_sparkle.mp3
get $MI/pop-sound-effect_AsEdnw2.mp3       public/xs/sfx/mi/pop_bubble.mp3
get $MI/boing_lmke36X.mp3                  public/xs/sfx/mi/boing.mp3
get $MI/wii-keyboard-click-3.mp3           public/xs/sfx/mi/typing_tick.mp3
get $MI/glitch-gameboy-xc.mp3              public/xs/sfx/mi/glitch_static.mp3
get $MI/flamewhoosh.mp3                    public/xs/sfx/mi/film_burn.mp3
get $MI/thud-sfx.mp3                       public/xs/sfx/mi/impact_thud.mp3
get $MI/vine-boom.mp3                      public/xs/sfx/mi/vine_boom.mp3
get $MI/riser-suspense.mp3                 public/xs/sfx/mi/riser.mp3
get $MI/vine-shock.mp3                     public/xs/sfx/mi/shock.mp3

#    from Myinstants (legacy VVER2 meme sounds)
get $MI/bass-drop-vine-boom.mp3               public/xs/sfx/vineboom.mp3
get $MI/cash-register-cha-ching_6aNWTGV.mp3   public/xs/sfx/cash.mp3
get $MI/bruh-sound-effect_WstdzdM.mp3         public/xs/sfx/bruh.mp3
get $MI/crowd-reaction-shock.mp3              public/xs/sfx/crowdshock.mp3
get $MI/audio-glitch.mp3                      public/xs/sfx/glitch.mp3
get $MI/808-bass-boom.mp3                     public/xs/sfx/boom.mp3
get $MI/fast-whoosh.mp3                       public/xs/sfx/fastwhoosh.mp3
#    keyboard typing (for *ACTION* captions): the original file's source is unknown;
#    this uses the EDITING RESOURCES typing SFX as the stand-in
cp_r "typing sfx.mp3"                      public/xs/sfx/keys.mp3

# 3) Meme overlays
cp_r "think.png"  public/xs/meme/think.png
cp_r "laugh.png"  public/xs/meme/laugh.png
cp_r "rizz.png"   public/xs/meme/rizz.png
cp_r "money fall.mp4" public/xs/meme/moneyfall.mp4
cp_r "a-few-moments-later-video-clips-no-copyright-c-free-video-memes-ytmp4.savetube.vip.mp4" public/xs/meme/fewmoments.mp4
#    money rain with the green screen keyed out (VP9 with alpha)
[ -s public/xs/meme/moneyfall_a.webm ] || ffmpeg -nostdin -v error -y -i public/xs/meme/moneyfall.mp4 -t 10 \
  -vf "chromakey=0x0dff00:0.18:0.08,despill=type=green,scale=540:960,format=yuva420p" -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 3M -an public/xs/meme/moneyfall_a.webm

# 4) Fire burst overlay (Mixkit stock video 48288), used only if a project asks for it
get https://assets.mixkit.co/videos/48288/48288-720.mp4 public/xs/fire.mp4

# 5) Songs (all from EDITING RESOURCES / BGSONGS)
B="$R/BGSONGS"
s() { [ -s "footage/xstariix/songs/$2" ] || cp "$B/$1" "footage/xstariix/songs/$2" || echo "  ! missing song: $1"; }
s "yung kai - blue (Lyrics).mp3"                                    blue.mp3      # slowed to 0.84x in projects
s "FUNK ABNORMAL (Slowed) - DJ V12.mp3"                             funkab.mp3
s "Impostor Syndrome.mp3"                                           impostor.mp3
s "Paul Russell - Lil Boo Thang (Official Video).mp3"               lilboo.mp3
s "OMI - Cheerleader (Felix Jaehn Remix) (Official Video) [Ultra Records].mp3" cheer.mp3

echo "done. sfx: $(ls public/xs/sfx | wc -l), mi_sfx: $(ls public/xs/sfx/mi | wc -l), meme: $(ls public/xs/meme | wc -l), songs: $(ls footage/xstariix/songs | wc -l)"
