import yt_dlp

YDL_OPTS = {
    "quiet": True,
    "no_warnings": True,
    "format": "bestaudio/best",
    "extract_flat": False,
    "skip_download": True,
}

async def search_and_extract(query):
    ydl = yt_dlp.YoutubeDL(YDL_OPTS)
    try:
        if query.startswith("http"):
            info = ydl.extract_info(query, download=False)
        else:
            info = ydl.extract_info(f"ytsearch1:{query}", download=False)
            if "entries" in info:
                info = info["entries"][0]
        audio_url = info["url"]
        return info, None
    except Exception as e:
        return None, str(e)