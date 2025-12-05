import yt_dlp
import os

def download_audio(youtube_url):
    current_dir = os.path.dirname(os.path.abspath(__file__))

    ydl_opts = {
        'format': 'bestaudio',
        'outtmpl': os.path.join(current_dir, '%(title)s.%(ext)s'),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'nocheckcertificate': True,  # ✅ 允许无证书尝试下载
        'noplaylist': True,
        'quiet': False,
        'geo_bypass': True,          # ✅ 尝试绕过地区限制
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([youtube_url])


if __name__ == '__main__':
    youtube_link = "https://www.youtube.com/watch?v=32si5cfrCNc&list=RD32si5cfrCNc&start_radio=1"
    download_audio(youtube_link)
