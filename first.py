from TikTokApi import TikTokApi
import asyncio
import os
import json
import pandas as pd
from second import process_result
import sys
ms_token = os.environ.get("s4VizXQFvVfbZ6GzbXIO2THDF4WGp73JkH1X_ZmpNt9u8ahfjmoqdTi_8b2-uzGdTmInx62OHfzRCxCuWqMceEYxYoP1D3AkNfL-2eSmUXLHFsXJTfOGkYH_qmcpSrg46RUxPf7alabXVPvVxg5mUxsmX88", None) # get your own ms_token from your cookies on tiktok.com

async def trending_videos(hastag):
    result=[]
    async with TikTokApi() as api:
        await api.create_sessions(ms_tokens=[ms_token], num_sessions=1, sleep_after=3, browser=os.getenv("TIKTOK_BROWSER", "chromium"))
        async for video in api.trending.videos(count=30):
            result.append(video.as_dict)
    return result

async def main(hastag):
    trends= await trending_videos(hastag)
    flattened_data = process_result(trends)
    # with open('export.json','w') as f:
    #     json.dump(flattened_data,f,indent=4)
    df=pd.DataFrame.from_dict(flattened_data,orient='index')
    df.to_csv('tiktokdata.csv',index=False)
 

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))


 