import os

ENTRY = """LOCK LOOK Milo,8:round face,copper bob,teal clip(left),3 freckles/cheek,mustard hoodie#E8A33D,navy shorts,4-heads tall.
1 SHEET front/side/back/3-4+6 faces;pick hero,freeze sheet/palette/wardrobe/props,no identity re-roll.
2 PROMPT '[anchor]+[action/pose/expression],[place/props],[shot/lens/camera],[light],flat2D' NEG 'new child,hair/outfit change,extra fingers,bad face,text,morph'
3 LOCK seed4217;char-ref/IP-Adapter.8,style.35,LoRA.7;image-to-video keyframes,low motion,denoise.45;lock wardrobe/props/bg;cut on action,last=next first+6f dissolve;3-5s,1 action/shot.
4 SOUND voice:30s clean clone,fixed pitch/pace;<=12 words/shot,.3s pauses,TTS first,lip-sync,vowel mouths;room-tone,music-22dB under speech,SFX on contact;-14LUFS/-1dB.
5 QC 1st/mid/last vs sheet(clip,freckles,hoodie,proportions),reject drift;inpaint artifacts,deflicker,upscale2x last,12>24fps if smooth;1080p H.264/16Mbps/AAC48k.
FIX drift>ref.9/less motion;swap>restate hex;flicker>shorten/deflicker;lips>retime/fewer words."""

def main():
    os.umask(0o022)
    os.makedirs("/output", mode=0o755, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
