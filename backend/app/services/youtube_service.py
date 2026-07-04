from yt_dlp import YoutubeDL


def extract_video_id(url):
    if "youtu.be" in url:
        return url.split("youtu.be/")[1]

    elif "youtube.com/watch" in url:
        return url.split("v=")[1]

    else:
        return None


def get_video_info(url):
    ydl_opts = {
        "quiet": True
    }

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)

    return {
        "title": info.get("title"),
        "author": info.get("uploader"),
        "length": info.get("duration"),
        "views": info.get("view_count"),
        "publish_date": info.get("upload_date")
    }


if __name__ == "__main__":
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

    print("Video ID:", extract_video_id(url))
    print(get_video_info(url))