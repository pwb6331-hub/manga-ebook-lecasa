import asyncio
import edge_tts
import os

# 3 pages, 12 panel dialogues about the RMB exchange rate story
dialogues = {
    "1_1": ("艾瑪", "zh-TW-HsiaoChenNeural", "阿哲，今天的人民幣匯率居然飆到歷史新高了！"),
    "1_2": ("阿哲", "zh-TW-YunJheNeural", "什麼？我看看...天啊，這匯率也太誇張了吧！"),
    "1_3": ("艾瑪", "zh-TW-HsiaoChenNeural", "這下子換匯成本要增加好多，怎麼辦？"),
    "1_4": ("阿哲", "zh-TW-YunJheNeural", "可是款項今天一定要匯出去，避不掉了。"),
    "2_1": ("艾瑪", "zh-TW-HsiaoChenNeural", "真的要現在換嗎？我的心都在滴血了。"),
    "2_2": ("阿哲", "zh-TW-YunJheNeural", "為了這批防護建材，只能硬著頭皮換了。"),
    "2_3": ("艾瑪", "zh-TW-HsiaoChenNeural", "手續費和匯差加起來，損失好多啊！"),
    "2_4": ("阿哲", "zh-TW-YunJheNeural", "確認一下收款帳戶，安全第一，別匯錯了。"),
    "3_1": ("艾瑪", "zh-TW-HsiaoChenNeural", "我要按下確認鍵了喔...真的要按了喔..."),
    "3_2": ("阿哲", "zh-TW-YunJheNeural", "閉上眼睛按下去吧！長痛不如短痛。"),
    "3_3": ("艾瑪", "zh-TW-HsiaoChenNeural", "成功匯出兩萬元人民幣。嗚嗚，我的錢錢不見了，好捨不得..."),
    "3_4": ("阿哲", "zh-TW-YunJheNeural", "別難過，建材順利運到馬祖，工程就能如期完工了！")
}

async def generate_speech(key, speaker, voice, text, dest_dir):
    output_path = os.path.join(dest_dir, f"audio_{key}.mp3")
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_path)
    print(f"Generated TTS for panel {key}: {output_path}")

async def main():
    dest_dir = r"E:\2026GEM-SKILL\manga_project\audio"
    os.makedirs(dest_dir, exist_ok=True)
    
    print("Starting batch TTS generation for RMB exchange story...")
    tasks = []
    for key, (speaker, voice, text) in dialogues.items():
        tasks.append(generate_speech(key, speaker, voice, text, dest_dir))
    
    await asyncio.gather(*tasks)
    print("All 12 TTS audio files generated successfully!")

if __name__ == "__main__":
    asyncio.run(main())
