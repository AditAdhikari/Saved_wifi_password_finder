import yt_dlp

url = input("Enter the YouTube video URL: ")

# Configuration options
ydl_opts = {
    # Downloads the best progressive MP4 stream (similar to your old script)
    'format': 'best[ext=mp4]', 
    'outtmpl': 'downloads/%(title)s.%(ext)s',
}

try:
    print("Downloading...")
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    print("Download completed successfully!")
except Exception as e:
    print(f"An error occurred: {e}")