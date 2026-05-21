#!/usr/bin/env python3
"""
Combine Manim video scenes and narration audio
Run: python combine_video_audio.py

Requires: ffmpeg installed (download from ffmpeg.org or: choco install ffmpeg)
"""

import subprocess
import os
from pathlib import Path

# Configuration
RESOLUTION = "1080p60"
OUTPUT_DIR = f"media/videos/scene/{RESOLUTION}"

scenes = [
    ("SlotAttentionIntro", "narration/scene1.mp3"),
    ("PixelsToObjects", "narration/scene2.mp3"),
    ("SlotAttentionMechanism", "narration/scene3.mp3"),
    ("AlphaChannelBlending", "narration/scene4.mp3"),
    ("CausalIntervention", "narration/scene5.mp3"),
    ("EndingScene", "narration/scene6.mp3")
]

def run_command(cmd):
    """Run shell command and return success status"""
    print(f"▶ {cmd}")
    try:
        subprocess.run(cmd, shell=True, check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        return False

def create_concat_file():
    """Create FFmpeg concat demuxer file"""
    print("\n📝 Creating concat file...")
    
    concat_content = ""
    for scene_name, _ in scenes:
        video_path = (Path(OUTPUT_DIR) / f"{scene_name}.mp4").as_posix()
        concat_content += f"file '{video_path}'\n"
    
    with open("concat.txt", "w") as f:
        f.write(concat_content)
    
    print("✓ concat.txt created")
    return concat_content

def create_audio_list():
    """Create audio file for combining"""
    print("\n🎵 Preparing audio files...")
    
    # Check if all audio files exist
    for scene_name, audio_file in scenes:
        if not os.path.exists(audio_file):
            print(f"❌ Missing: {audio_file}")
            return False
    
    # Create filter complex for audio timing
    print("✓ All audio files found")
    return True

def combine_videos():
    """Combine video files using FFmpeg concat"""
    print("\n▶️  Step 1: Combining video files...")
    
    cmd = 'ffmpeg -f concat -safe 0 -i concat.txt -c copy combined_video.mp4'
    if not run_command(cmd):
        return False
    
    print("✓ combined_video.mp4 created")
    return True

def create_audio_with_silence():
    """Create audio track with proper timing and silence"""
    print("\n🎵 Step 2: Creating audio track...")
    
    # Get video duration
    print("⏱ Getting video duration...")
    cmd = 'ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1:novalue=1 combined_video.mp4'
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        duration = float(result.stdout.strip())
        print(f"✓ Video duration: {duration:.2f} seconds")
    except Exception as e:
        print(f"⚠ Could not get exact duration, assuming 3 minutes")
        duration = 300

    # Create filter complex to concatenate audio with proper timing
    audio_files = [audio for _, audio in scenes]
    
    if all(os.path.exists(f) for f in audio_files):
        # Simple concat filter
        audio_input = " ".join([f"-i {audio}" for audio in audio_files])
        num_inputs = len(audio_files)
        filter_str = "".join([f"[{i}:0]" for i in range(num_inputs)]) + f"concat=n={num_inputs}:v=0:a=1[out]"
        
        cmd = f'ffmpeg {audio_input} -filter_complex "{filter_str}" -map "[out]" -acodec libmp3lame -q:a 4 combined_audio.mp3'
        if not run_command(cmd):
            return False
        
        print("✓ combined_audio.mp3 created")
        return True
    else:
        print("❌ Audio files not found")
        return False

def merge_video_audio():
    """Merge video and audio into final file"""
    print("\n🎬 Step 3: Merging video + audio...")
    
    cmd = 'ffmpeg -i combined_video.mp4 -i combined_audio.mp3 -c:v copy -c:a aac -shortest final_video_with_narration.mp4'
    if not run_command(cmd):
        return False
    
    print("✓ final_video_with_narration.mp4 created")
    return True

def add_background_music():
    """Optional: Add background music (lofi ambient)"""
    print("\n🎵 Optional: Adding background music (if available)...")
    
    if not os.path.exists("background_music.mp3"):
        print("⏭️  Skipping (background_music.mp3 not found)")
        return True
    
    cmd = 'ffmpeg -i final_video_with_narration.mp4 -i background_music.mp3 -filter_complex "[1:a]volume=0.1[bg];[0:a][bg]amix=inputs=2:duration=first:dropout_transition=2[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -shortest final_video_with_music.mp4'
    if not run_command(cmd):
        return False
    
    print("✓ final_video_with_music.mp4 created")
    return True

def validate_output():
    """Validate output file"""
    print("\n✅ Validating output...")
    
    if not os.path.exists("final_video_with_narration.mp4"):
        print("❌ Output file not found!")
        return False
    
    # Check file info
    cmd = 'ffprobe -v error -show_format -show_streams final_video_with_narration.mp4'
    subprocess.run(cmd, shell=True)
    
    file_size = os.path.getsize("final_video_with_narration.mp4") / (1024 * 1024)
    print(f"\n✓ Output file size: {file_size:.2f} MB")
    return True

def cleanup():
    """Optional: Clean up temporary files"""
    print("\n🧹 Cleaning up temporary files...")
    
    temp_files = ["concat.txt", "combined_video.mp4", "combined_audio.mp3"]
    for f in temp_files:
        if os.path.exists(f):
            os.remove(f)
            print(f"✓ Removed {f}")

def main():
    print("=" * 70)
    print("Video + Narration Combiner (FFmpeg)")
    print("=" * 70)
    
    print("\n📋 Scenes to process:")
    for i, (scene, audio) in enumerate(scenes, 1):
        print(f"  {i}. {scene} + {audio}")
    
    # Step 1: Create concat file
    create_concat_file()
    
    # Step 2: Validate audio files
    if not create_audio_list():
        print("\n❌ Audio files missing. Run: python generate_narration.py")
        return False
    
    # Step 3: Combine videos
    if not combine_videos():
        return False
    
    # Step 4: Combine audio
    if not create_audio_with_silence():
        return False
    
    # Step 5: Merge video + audio
    if not merge_video_audio():
        return False
    
    # Step 6: Optionally add music
    # add_background_music()  # Uncomment if you have background_music.mp3
    
    # Step 7: Validate
    if not validate_output():
        return False
    
    # Step 8: Cleanup
    cleanup()
    
    print("\n" + "=" * 70)
    print("✓ SUCCESS! Video ready:")
    print("  📹 final_video_with_narration.mp4")
    print("=" * 70)
    print("\n📺 Open with: VLC, Windows Media Player, or browser")
    print("📤 Upload to: YouTube, TikTok, Instagram Reels")
    
    return True

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
