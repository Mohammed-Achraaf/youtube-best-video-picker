import requests
import sys
import yt_dlp
import os
import requests

def youtube_search(query,api_key, max_results=3): #You can increase the amount of videos the LLM chooses from default is 3
    url = "https://www.googleapis.com/youtube/v3/search"
    params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": max_results,
        "key": api_key
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "error" in data:
        raise Exception(f"API error {data['error']['code']}: {data['error']['message']}")

    if response.status_code != 200:
        raise Exception(f"Request failed with status {response.status_code}")

    videos = []
    for item in data.get("items", []):
        video = {
            "url": f"https://www.youtube.com/watch?v={item['id']['videoId']}"
        }
        videos.append(video)
    urls =[video.get('url') for video in videos]
    return urls



def format_duration(seconds_str):

    
    total_seconds = int(seconds_str)
    
    
    days = total_seconds // 86400  
    remaining = total_seconds % 86400
    hours = remaining // 3600 
    remaining = remaining % 3600
    minutes = remaining // 60   
    seconds = remaining % 60
    
    dur = ""
    if days > 0:
        dur += (f"{days}d ")
    
    if hours > 0:
        dur += (f"{hours}hrs ")
    
    if minutes > 0:
        dur += (f"{minutes}m ")
    
    if seconds > 0:
        dur += (f"{seconds}s")
    
    return dur

def ExtractMetaData(videos):
    MetaData =[]
    urls = videos
    ydl_opts = {'quiet': True, 'encoding': 'utf-8'}

    for url in urls:
        if "youtube.com" not in url and "youtu.be" not in url:
            print("Please enter a valid YouTube URL")
            return


        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
        except Exception as e:
            print("\x1b[0;31m"+"Failed to extract metadata:"+"\x1b[0m", e)
            return

        fields = [
            'title', 'channel',  'duration', 
            'view_count', 'like_count', 'description'
        ] # default fields that Tthe LLM decides from if you want more metadata fields visit https://github.com/yt-dlp/yt-dlp#extractor-options

        data = {field: info.get(field, "") for field in fields}
        data['url']=url

        
        if data['duration']:
            data['duration'] = format_duration(data['duration'])
        MetaData.append(data)
        
    return MetaData



