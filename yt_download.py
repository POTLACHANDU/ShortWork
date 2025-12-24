import yt_dlp
import sys
import os

def download_audio_320k(yt_url, output_path='.'):
    ydl_opts = {
        # Try different format combinations
        'format': 'bestaudio/best',
        # Alternative format selections:
        # 'format': 'ba/b',
        # 'format': 'best[height<=720]',
        'outtmpl': f'{output_path}/%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }],
        'postprocessor_args': [
            '-ac', '2',
            '-ar', '48000',
        ],
        # Additional options to bypass restrictions
        'extractaudio': True,
        'audioformat': 'mp3',
        'audioquality': '0',  # Highest quality
        # Use different user agent
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        },
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(yt_url, download=True)
            print(f"✅ Successfully downloaded: {info.get('title', 'Unknown')}")
            print(f"🎵 Audio quality: 320k MP3")
            return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    print("🎧 YouTube Audio Downloader (320k MP3) - Multi-Download Mode")
    print("-" * 50)
    
    # Get output directory once
    output_dir = input("📁 Output directory (press Enter for current folder): ").strip()
    if not output_dir:
        output_dir = '.'
    
    # Create directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"📁 Created directory: {output_dir}")
    
    download_count = 0
    
    while True:
        print("\n" + "="*50)
        print(f"Download session - {download_count} file(s) downloaded so far")
        print("="*50)
        
        # Get URL from user
        url = input("\n🔗 Enter YouTube URL (or type 'exit' to quit): ").strip()
        
        if url.lower() in ['exit', 'quit', 'q', 'stop']:
            print(f"\n🎉 Download session completed! Total files downloaded: {download_count}")
            print("👋 Thank you for using YouTube Audio Downloader!")
            break
        
        if not url:
            print("❌ No URL provided. Please try again.")
            continue
        
        print("⏳ Downloading... This may take a few minutes.")
        
        if download_audio_320k(url, output_dir):
            download_count += 1
            print(f"✅ Download successful! ({download_count} total)")
        else:
            print("❌ Download failed. Please check the URL and try again.")
        
        # Ask if user wants to continue
        print("\n" + "-"*30)
        continue_choice = input("Do you want to download another file? (y/n): ").strip().lower()
        if continue_choice not in ['y', 'yes', '']:
            print(f"\n🎉 Download session completed! Total files downloaded: {download_count}")
            print("👋 Thank you for using YouTube Audio Downloader!")
            break

if __name__ == "__main__":
    main() 