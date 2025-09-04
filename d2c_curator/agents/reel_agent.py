import os
from moviepy import ImageClip, concatenate_videoclips, AudioFileClip

class ReelAgent:
    def __init__(self, duration_per=3, out_file="data/reel.mp4"):
        self.duration_per = duration_per
        self.out_file = out_file

    def run(self, image_files, music_path=None):
        clips = []
        for img in image_files:
            clip = ImageClip(img).with_duration(self.duration_per)
            clips.append(clip)

        final = concatenate_videoclips(clips, method="compose")

        # Optional background music
        if music_path and os.path.exists(music_path):
            try:
                audio = AudioFileClip(music_path).volumex(0.2)
                final = final.with_audio(audio)
            except Exception as e:
                print(f"⚠️ Failed to load audio ({music_path}): {e}")
                print("Proceeding without background audio.")
        else:
            print("ℹ️ No music file provided → exporting video without audio")

        # Write final video
        final.write_videofile(self.out_file, fps=30, codec="libx264")
        print(f"🎬 Reel saved → {self.out_file}")
        return self.out_file
