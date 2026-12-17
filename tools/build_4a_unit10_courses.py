# -*- coding: utf-8 -*-
"""Build Unit 10 D56–D60 from original exercises grounded in B012."""
from pathlib import Path
from random import Random

from build_4a_starter_courses import (
    a, word, sentence, response, dialogue, passage_statement, parent_note,
    json_write, child_listening, child_speaking, answer_text, transcript_text,
)
from build_4a_unit2_courses import SECTION_SPECS, make_section, child_catalog_entry
from build_4a_unit1_unit2_review_courses import audio_plan

ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT / "content/drafts/4A-T1-W01-UNIT10"
PREFIX = ROOT / "docs/course-batches/2026-12-17-4A-Unit10-D56-D60"
META = {
    56: ("天气词和喜欢的日子", "p79-p81", "L1", 12, 10, [2, 2, 2, 2, 3], "听辨晴、阴、风、雨、雪及天气预报词汇，结合歌曲把家庭成员与天气和活动配对。"),
    57: ("教室里的天气预报", "p79-p82", "L1", 14, 10, [2, 2, 2, 2, 3], "从上海与奥克兰的天气预报对话中听出城市、天气、温度和季节，辨读四个重音词。"),
    58: ("询问各地天气", "p79-p83", "L2", 17, 12, [2, 2, 2, 2, 3], "运用 How’s the weather ...? 和 It’s ... 句型，根据图表和卡片对照不同城市的天气与气温。"),
    59: ("动物天气预报员", "p79-p85", "L2", 21, 12, [1, 2, 2, 2, 3], "从《Special weather reporters》故事中听出雨前四种动物的表现及小羊赶回家的经过。"),
    60: ("双城天气预报综合", "p79-p86", "L3", 25, 12, [1, 1, 2, 2, 3], "综合运用天气词、气温表达、天气问答和动物预报线索，听懂并播报双城天气预报。"),
}
SOURCES = {
    56: "p80 Topic words；p81 Song time《We like different days》、Quick tip（rain–rainy 等）及 Think and speak 示例。",
    57: "p82 Talking time《The weather reports》中 Shenshen（上海周一 5°C）与 James（奥克兰 23°C 夏季）对话及 Stress 四词。",
    58: "p83 Talking time B 表格、C 部分上海周一 9°C（cold and windy）示例卡及 Find the rule 问答句型。",
    59: "p84–85 Story time《Special weather reporters》的陆龟、蜻蜓、鱼、蜘蛛雨前迹象及小羊赶回家遇大雨。",
    60: "p86 Project《Weather reports for two cities》的上海周四 4°C 示例与播报框架；复现 p81–85 天气词与动物线索。",
}
DATA = {
    56: {
        "words": [
            ("sunny", "sunny|rainy|snowy", 0),
            ("cloudy", "windy|cloudy|sunny", 1),
            ("windy", "rainy|snowy|windy", 2),
            ("weather report", "weather report|weather|degree", 0),
        ],
        "sentences": [
            ("Father likes sunny days. He runs in the sun.", "Father likes sunny days. He runs in the sun.", True),
            ("Mother likes cloudy days. She listens to the rain.", "Mother likes rainy days. She listens to the rain.", False),
            ("Brother likes windy days. He flies kites in the wind.", "Brother likes windy days. He flies kites in the wind.", True),
            ("Sister likes snowy days. She paints beautiful clouds.", "Sister likes cloudy days. She paints beautiful clouds.", False),
        ],
        "responses": [
            ("Which weather word comes from the word rain?", "Rainy.|Cloudy.|Windy.", 0),
            ("In the song, who runs in the sun?", "Mother.|Father.|Sister.", 1),
            ("In the song, what does Brother do in the wind?", "He listens to the rain.|He plays in the snow.|He flies kites.", 2),
            ("In the song, what do I do on snowy days?", "I play in the snow.|I paint beautiful clouds.|I run in the sun.", 0),
        ],
        "dialogues": [
            (["What days does Mother like in the song?", "She likes rainy days. She listens to the rain."], "What does Mother do on rainy days?", "She listens to the rain.|She runs in the sun.|She flies kites.", 0),
            (["What days does Sister like?", "She likes cloudy days. She paints beautiful clouds."], "Which weather does Sister like?", "Windy days.|Cloudy days.|Snowy days.", 1),
            (["What days does my father like in Think and speak?", "He likes snowy days. He skis on the snow."], "What does he do on the snow?", "He runs.|He paints.|He skis.", 2),
            (["Does the family like the same weather?", "No, my family like different days. We enjoy different weather."], "What does the family enjoy?", "Different weather.|Only rainy days.|Only cloudy days.", 0),
        ],
        "passage": "My family like different days. Father likes sunny days and runs in the sun. Mother likes rainy days and listens to the rain. Sister likes cloudy days and paints beautiful clouds. Brother likes windy days and flies kites in the wind. I like snowy days and play in the snow. We enjoy different weather.",
        "statements": [
            ("Father likes sunny days.", True),
            ("Mother paints beautiful clouds.", False),
            ("Brother flies kites in the wind.", True),
            ("The speaker likes rainy days best.", False),
        ],
        "repeat": [
            "Father likes sunny days.", "Mother likes rainy days.", "Sister paints beautiful clouds.",
            "Brother flies kites in the wind.", "I play in the snow.", "We enjoy different weather.",
        ],
        "qa": [
            ("In the song, what days does Father like?", "Father likes sunny days.", "爸爸喜欢晴天。"),
            ("In the song, what does Mother do on rainy days?", "She listens to the rain.", "她听雨声。"),
            ("In the song, what does Brother do in the wind?", "He flies kites in the wind.", "他在风中放风筝。"),
            ("In the song, what do you do on snowy days?", "I play in the snow.", "我在雪里玩。"),
        ],
    },
    57: {
        "words": [
            ("weather", "weather|different|today", 0),
            ("degree", "weather|degree|today", 1),
            ("different", "degree|today|different", 2),
            ("today", "today|sunny|rainy", 0),
        ],
        "sentences": [
            ("Shenshen and James are writing weather reports in class.", "Shenshen and James are writing weather reports in class.", True),
            ("It is only five degrees in Shanghai. It is warm and sunny.", "It is only five degrees in Shanghai. It is cold and rainy.", False),
            ("Auckland is James’s hometown.", "Auckland is James’s hometown.", True),
            ("It is cold and rainy in Auckland today.", "It is warm and sunny in Auckland today.", False),
        ],
        "responses": [
            ("What are Shenshen and James writing in class?", "Weather reports.|Birthday letters.|Breakfast menus.", 0),
            ("What day is it in Shenshen’s weather report?", "Sunday.|Monday.|Thursday.", 1),
            ("What is the temperature in Shanghai in Shenshen’s report?", "23°C|9°C|5°C", 2),
            ("What season is it in Auckland in James’s report?", "Summer.|Autumn.|Winter.", 0),
        ],
        "dialogues": [
            (["Here is my weather report. Would you like to see it, James?", "Sure."], "What does Shenshen show James?", "Her weather report.|Her song.|Her storybook.", 0),
            (["Today is Monday. It’s only five degrees in Shanghai.", "Well done! I like your weather report."], "What does James say about Shenshen’s report?", "He does not see it.|He likes it.|He changes it.", 1),
            (["Look, it’s my weather report for my hometown, Auckland.", "Let me see. How’s the weather in Auckland today?"], "Which city is James’s hometown?", "Shanghai.|London.|Auckland.", 2),
            (["It’s warm and sunny. It’s twenty-three degrees.", "Wow. Is it summer there?", "Yes, it is."], "What is the temperature in Auckland?", "23°C|5°C|4°C", 0),
        ],
        "passage": "Shenshen and James are writing weather reports in class. In Shenshen’s report, today is Monday. It is cold and rainy in Shanghai, and it is only five degrees. James writes a weather report for his hometown, Auckland. It is warm and sunny in Auckland. It is twenty-three degrees, and it is summer there.",
        "statements": [
            ("Shenshen and James are in class.", True),
            ("It is warm and sunny in Shanghai.", False),
            ("Auckland is James’s hometown.", True),
            ("It is five degrees in Auckland.", False),
        ],
        "repeat": [
            "Here is my weather report.", "It’s only five degrees in Shanghai.", "It’s cold and rainy.",
            "Let me see.", "How’s the weather in Auckland today?", "It’s warm and sunny.",
        ],
        "qa": [
            ("What day is it in Shenshen’s weather report?", "Today is Monday.", "今天是星期一。"),
            ("How’s the weather in Shanghai in Shenshen’s report?", "It’s cold and rainy.", "天气又冷又多雨。"),
            ("How’s the weather in Auckland today?", "It’s warm and sunny.", "天气又暖和又晴朗。"),
            ("In James’s report, is it summer in Auckland?", "Yes, it is.", "是的，那里是夏天。"),
        ],
    },
    58: {
        "words": [
            ("warm and sunny", "warm and sunny|cold and rainy|cold and windy", 0),
            ("cold and rainy", "warm and sunny|cold and rainy|cold and snowy", 1),
            ("cold and windy", "warm and sunny|cold and rainy|cold and windy", 2),
            ("nine degrees", "nine degrees|five degrees|twenty-three degrees", 0),
        ],
        "sentences": [
            ("Today is Monday. It’s cold and windy in Shanghai.", "Today is Monday. It’s cold and windy in Shanghai.", True),
            ("It’s nine degrees in Auckland.", "It’s nine degrees in Shanghai.", False),
            ("How’s the weather in Shanghai today? It’s cold and rainy.", "How’s the weather in Shanghai today? It’s cold and rainy.", True),
            ("How’s the weather in Auckland today? It’s cold and windy.", "How’s the weather in Auckland today? It’s warm and sunny.", False),
        ],
        "responses": [
            ("Which question asks about the weather in Shanghai?", "How’s the weather in Shanghai today?|What time is it in Shanghai?|Where is Shanghai?", 0),
            ("In the card on page eighty-three, how is the weather in Shanghai on Monday?", "Warm and sunny.|Cold and windy.|Cold and snowy.", 1),
            ("In the card on page eighty-three, what is the temperature in Shanghai?", "5°C|23°C|9°C", 2),
            ("Which city is twenty-three degrees and warm and sunny?", "Auckland.|Shanghai.|London.", 0),
        ],
        "dialogues": [
            (["How’s the weather in Auckland today?", "It’s warm and sunny. It’s twenty-three degrees."], "What is the weather in Auckland?", "Warm and sunny.|Cold and windy.|Cold and rainy.", 0),
            (["How’s the weather in Shanghai today?", "It’s cold and rainy. It’s five degrees."], "What temperature does the speaker say?", "9°C|5°C|23°C", 1),
            (["Read the weather card for Shanghai.", "Today is Monday. It’s cold and windy in Shanghai. It’s nine degrees."], "Which weather is on the card?", "Warm and sunny.|Cold and rainy.|Cold and windy.", 2),
            (["Is the weather the same in Shanghai and Auckland?", "No, it is cold in Shanghai and warm in Auckland."], "What can we learn from the two cities?", "Weather can be different in different places.|Both cities are always warm.|Both cities have the same temperature.", 0),
        ],
        "passage": "We can talk about the weather in different places. In the chart, Shanghai is cold and rainy, and the temperature is five degrees. Auckland is warm and sunny, and it is twenty-three degrees in summer. On the example card for Shanghai, today is Monday. It is cold and windy, and it is nine degrees.",
        "statements": [
            ("In the chart, Shanghai is five degrees.", True),
            ("In the chart, Auckland is cold and rainy.", False),
            ("On the example card, Shanghai is cold and windy.", True),
            ("On the example card, Shanghai is twenty-three degrees.", False),
        ],
        "repeat": [
            "How’s the weather in Shanghai today?", "It’s cold and rainy in Shanghai.", "It’s cold and windy in Shanghai.",
            "It’s nine degrees.", "It’s twenty-three degrees in Auckland.", "I can talk about the weather in different places.",
        ],
        "qa": [
            ("How’s the weather in Auckland today?", "It’s warm and sunny.", "天气又暖和又晴朗。"),
            ("How’s the weather in Shanghai in Find the rule?", "It’s cold and rainy.", "天气又冷又多雨。"),
            ("In the card on page eighty-three, what is the weather in Shanghai?", "It’s cold and windy in Shanghai.", "上海又冷又多风。"),
            ("In the card on page eighty-three, what is the temperature in Shanghai?", "It’s nine degrees.", "气温是九度。"),
            ("What is the temperature in Auckland in the dialogue?", "It’s twenty-three degrees.", "气温是二十三度。"),
            ("Ask about the weather in Shanghai today.", "How’s the weather in Shanghai today?", "今天上海天气怎么样？"),
        ],
    },
    59: {
        "words": [
            ("weather reporter", "weather reporter|weather report|heavy rain", 0),
            ("tortoise", "lamb|tortoise|spider", 1),
            ("sign of rain", "heavy rain|umbrella|sign of rain", 2),
            ("hurry home", "hurry home|fly low|take back", 0),
            ("heavy rain", "heavy rain|sunny day|cold wind", 0),
        ],
        "sentences": [
            ("Little Lamb is on his way to his grandparents’ house.", "Little Lamb is on his way to his grandparents’ house.", True),
            ("Tortoise tells Little Lamb to take a kite with him.", "Tortoise tells Little Lamb to take an umbrella with him.", False),
            ("Little Lamb looks up, and there is no sign of rain.", "Little Lamb looks up, and there is no sign of rain.", True),
            ("Dragonflies are flying high.", "Dragonflies are flying low.", False),
            ("Very soon, a heavy rain begins to fall.", "Very soon, a heavy rain begins to fall.", True),
        ],
        "responses": [
            ("Where is Little Lamb going at the beginning of the story?", "To his grandparents’ house.|To school.|To the park.", 0),
            ("What does Tortoise tell Little Lamb to take?", "A coat.|An umbrella.|A weather card.", 1),
            ("What is on Tortoise’s back before the rain comes?", "A web.|Snow.|Some water.", 2),
            ("What are the fishes doing before the rain comes?", "Jumping out of the water.|Flying low.|Taking back their webs.", 0),
            ("What are the spiders doing before the rain comes?", "Flying low.|Taking back their webs.|Jumping out of the water.", 1),
        ],
        "dialogues": [
            (["My friend, you’d better take an umbrella with you.", "I look up, but there is no sign of rain."], "Why is Little Lamb surprised at first?", "There is no sign of rain in the sky.|He cannot find his grandparents’ house.|He does not have a friend.", 0),
            (["Look at the water on my back.", "What does that mean?", "The rain is coming soon."], "How does Tortoise know rain is coming?", "He reads a weather card.|He has some water on his back.|He hears heavy rain.", 1),
            (["Look at the animal weather reporters around you.", "Dragonflies are flying low, and fishes are jumping out of the water."], "Which animal is flying low?", "Fishes.|Spiders.|Dragonflies.", 2),
            (["And spiders are taking back their webs.", "I see. The rain is coming soon."], "What does Little Lamb understand now?", "The rain is coming soon.|It will be sunny soon.|The spiders are sleeping.", 0),
            (["What does Little Lamb do at the end?", "He hurries home, and a heavy rain begins to fall."], "What happens soon after Little Lamb hurries home?", "Snow begins to fall.|A heavy rain begins to fall.|The wind stops.", 1),
        ],
        "passage": "Little Lamb is on his way to his grandparents’ house. Tortoise tells him to take an umbrella. Little Lamb looks up and sees no sign of rain. Tortoise shows the water on his back and points to the animal weather reporters around them. Dragonflies are flying low, fishes are jumping out of the water, and spiders are taking back their webs. Little Lamb says he sees, and he hurries home. Very soon, a heavy rain begins to fall.",
        "statements": [
            ("Tortoise tells Little Lamb to take an umbrella.", True),
            ("Little Lamb sees dark rain right away when he looks up.", False),
            ("Dragonflies are flying low before the rain.", True),
            ("Spiders are jumping out of the water.", False),
            ("Little Lamb hurries home before a heavy rain begins to fall.", True),
        ],
        "repeat": [
            "You’d better take an umbrella with you.", "There is no sign of rain.", "The rain is coming soon.",
            "Dragonflies are flying low.", "Fishes are jumping out of the water.", "Spiders are taking back their webs.",
        ],
        "qa": [
            ("In the story, what does Tortoise tell Little Lamb to take?", "Tortoise tells him to take an umbrella.", "陆龟告诉他带一把伞。"),
            ("What is on Tortoise’s back?", "There is water on his back.", "他的背上有水。"),
            ("What are the dragonflies doing?", "Dragonflies are flying low.", "蜻蜓正在低飞。"),
            ("What are the fishes doing?", "Fishes are jumping out of the water.", "鱼正在跳出水面。"),
            ("What are the spiders doing?", "Spiders are taking back their webs.", "蜘蛛正在收网。"),
            ("What does Little Lamb do at the end of the story?", "Little Lamb hurries home.", "小羊赶快回家了。"),
        ],
    },
    60: {
        "words": [
            ("Thursday", "Thursday|Monday|Sunday", 0),
            ("four degrees", "five degrees|four degrees|nine degrees", 1),
            ("cold and sunny", "warm and sunny|cold and rainy|cold and sunny", 2),
            ("London", "London|Auckland|Shanghai", 0),
            ("Thanks for listening", "Let me see|Thanks for listening|I see", 1),
        ],
        "sentences": [
            ("This is the weather report for Shanghai today.", "This is the weather report for Shanghai today.", True),
            ("It’s Monday. It’s cold and sunny in Shanghai.", "It’s Thursday. It’s cold and sunny in Shanghai.", False),
            ("It’s only four degrees.", "It’s only four degrees.", True),
            ("Shenshen asks James about the weather in London.", "Shenshen asks Lily about the weather in London.", False),
            ("I can make a weather report.", "I can make a weather report.", True),
        ],
        "responses": [
            ("In the project on page eighty-six, what day is it in Shenshen’s report?", "Thursday.|Monday.|Friday.", 0),
            ("In Shenshen’s project report, how is the weather in Shanghai?", "Cold and rainy.|Cold and sunny.|Warm and sunny.", 1),
            ("In Shenshen’s project report, what is the temperature in Shanghai?", "5°C|9°C|4°C", 2),
            ("In the project, which city does Lily give a weather report for?", "London.|Auckland.|Shanghai.", 0),
            ("Which sentence ends Lily’s weather report?", "Let me see.|Thanks for listening!|There is no sign of rain.", 1),
        ],
        "dialogues": [
            (["Hello, I’m Shenshen. This is the weather report for Shanghai today.", "It’s Thursday. It’s cold and sunny. It’s only four degrees."], "What is the weather in Shanghai in Shenshen’s project report?", "Cold and sunny.|Cold and rainy.|Warm and sunny.", 0),
            (["How’s the weather in London, Lily?", "Hi, Shenshen. This is the weather report for London."], "Who gives the weather report for London?", "James.|Lily.|Shenshen.", 1),
            (["Change the noun wind into a weather word.", "Windy. And sun becomes sunny."], "Which pair follows the Quick tip?", "Cloud and clouds.|Rain and wind.|Wind and windy.", 2),
            (["How’s the weather in Auckland in James’s report?", "It’s warm and sunny. It’s twenty-three degrees."], "Which city is warm and sunny at twenty-three degrees?", "Auckland.|Shanghai.|London.", 0),
            (["Look at the special weather reporters.", "Tortoises have water on their backs, and dragonflies fly low before rain."], "What do these animal signs tell us?", "It is winter.|The rain is coming soon.|It is sunny all day.", 1),
        ],
        "passage": "Shenshen and Lily make weather reports for two cities. Shenshen gives the weather report for Shanghai today. It is Thursday. It is cold and sunny, and it is only four degrees. Then Shenshen asks Lily about the weather in London. Lily begins her weather report for London and ends with Thanks for listening.",
        "statements": [
            ("Shenshen and Lily make weather reports for two cities.", True),
            ("In Shenshen’s project report, it is Monday.", False),
            ("In Shenshen’s project report, Shanghai is cold and sunny.", True),
            ("Shenshen asks Lily about the weather in Auckland.", False),
            ("Lily ends her weather report with Thanks for listening.", True),
        ],
        "repeat": [
            "This is the weather report for Shanghai today.", "It’s Thursday.", "It’s cold and sunny.",
            "It’s only four degrees.", "How’s the weather in London, Lily?", "Thanks for listening!",
        ],
        "qa": [
            ("In the project, what day is it in Shenshen’s report?", "It’s Thursday.", "今天是星期四。"),
            ("In the project, how’s the weather in Shanghai?", "It’s cold and sunny.", "天气又冷又晴朗。"),
            ("In the project, what is the temperature in Shanghai?", "It’s only four degrees.", "气温只有四度。"),
            ("Ask Lily about the weather in London.", "How’s the weather in London, Lily?", "Lily，伦敦天气怎么样？"),
            ("How do you end a weather report?", "Thanks for listening!", "谢谢收听！"),
            ("What can you make after Unit ten?", "I can make a weather report.", "我会做一份天气预报。"),
        ],
    },
}


def build(day):
    title, pages, difficulty, lmins, smins, plays, _ = META[day]
    data = DATA[day]
    pair = f"4A-T1-W01-D{day}"
    cid = "L" + pair

    def tag(focus, micro=False):
        return a(pages, f"基础复练：{focus}" if micro else focus)

    groups = {
        "words": [word(text, opts.split("|"), answer, tag("天气词汇辨别", i == 0))
                  for i, (text, opts, answer) in enumerate(data["words"])],
        "sentences": [sentence(display, heard, "same" if same else "different", tag("信息对应", i == 0))
                      for i, (display, heard, same) in enumerate(data["sentences"])],
        "responses": [response(prompt, opts.split("|"), answer, tag("句型与问答对应", i == 0))
                      for i, (prompt, opts, answer) in enumerate(data["responses"])],
        "dialogues": [dialogue([["f" if i % 2 == 0 else "m", text] for i, text in enumerate(clips)],
                               question, opts.split("|"), answer, tag("天气情境与细节", i == 0))
                      for i, (clips, question, opts, answer) in enumerate(data["dialogues"])],
    }
    order = Random(day)
    for key in ("words", "responses", "dialogues"):
        questions = groups[key]
        positions = [(day + i) % 3 for i in range(len(questions))]
        order.shuffle(positions)
        for question, position in zip(questions, positions):
            options = question["options"]
            correct = options.pop(question["answer"])
            options.insert(position, correct)
            question["answer"] = position
    sections, next_id = [], 1
    for i, (sid, name, tip, key) in enumerate(SECTION_SPECS):
        section = make_section(sid, name, tip, plays[i], groups[key], cid, next_id)
        sections.append(section)
        next_id += len(section["questions"])
    last = make_section("passage", "听短文判断", "先听完整短文，再判断每句话是否正确", plays[4],
                        [passage_statement(text, answer, tag("短文取证")) for text, answer in data["statements"]],
                        cid, next_id)
    last.update(shared_audio=True, passage_audio=f"static/audio/listening/{cid}/p01.mp3",
                passage_transcript=[["n", data["passage"]]])
    sections.append(last)
    common = dict(weekly_batch_id="4A-T1-W01", study_pack=pair, pair_id=pair, publication_status="formal",
                  week=12, day=day-55, scope=f"4A Unit 10 {pages}", difficulty=difficulty)
    count = sum(len(section["questions"]) for section in sections)
    listening = dict(common, course_id=cid, title=f"四上·第{day}课｜Unit 10 {title}（听力）",
                     course_type="weekly_test" if day == 60 else "training", est_minutes=lmins,
                     scoring={"per_question": 100//count, "total": 100},
                     test_audio=f"static/audio/listening/{cid}/hello.mp3",
                     test_transcript=[["n", "Hello! Can you hear me? Let us begin."]], sections=sections)
    qs = [dict(type="repeat", text=text, tag=tag("教材句型跟读")) for text in data["repeat"]]
    qs += [dict(type="qa", question=q, expected=expected, hint=f"用完整句回答：{hint}",
                tag=tag("引导问答与信息对应", i in (0, 1)))
           for i, (q, expected, hint) in enumerate(data["qa"])]
    for i, q in enumerate(qs, 1):
        q.update(id=i, audio=f"static/audio/speaking/S{pair}/q{i:02d}.mp3", parent_note=parent_note(q["tag"]))
    speaking = dict(common, course_id="S"+pair, title=f"四上·第{day}课｜Unit 10 {title}（口语）",
                    course_type="weekly_review" if day == 60 else "training", est_minutes=smins,
                    preview_first_demo=True, questions=qs)
    return listening, speaking


def documents(pairs):
    def media_link(repo_path, label=None):
        return f"[{label or Path(repo_path).name}](../../{repo_path})"

    mapping = ["# Unit 10 D56–D60 教材与课程映射", "",
               "使用确认版 4A B012 p79–86。配对听力与口语共用教材页段。",
               "", "| 课次 | 教材范围 | 听力／口语题数 | 学习目标 | 题源 |", "|---|---|---:|---|---|"]
    parent = ["# Unit 10 D56–D60 家长版答案与原文", "", "听力原文为依据确认版教材编写的练习。", ""]
    for lc, sc in pairs:
        day = int(lc["course_id"][-2:])
        title, pages, *_, goal = META[day]
        mapping.append(f"| D{day} | {pages} | {sum(len(s['questions']) for s in lc['sections'])}／{len(sc['questions'])} | {goal} | {SOURCES[day]} |")
        parent += [f"## D{day} {title}", "", f"教材范围 {pages}，配对 {lc['pair_id']}。", "",
                   goal, "", SOURCES[day], "", media_link(lc["test_audio"], "听力试音"), ""]
        for sec in lc["sections"]:
            parent += [f"### {sec['name']}（最多{sec['max_plays']}次）", ""]
            if sec.get("shared_audio"):
                parent += [sec["passage_transcript"][0][1], "", media_link(sec["passage_audio"], "共用短文音频"), ""]
            parent += ["| 题号 | 原文／题干 | 答案 | 来源标签 | 音频 |", "|---:|---|---|---|---|"]
            for q in sec["questions"]:
                sound = media_link(q["audio"]) if q.get("audio") else "共用短文"
                parent.append(f"| {q['id']} | {transcript_text(q)} | {answer_text(q)} | {q['tag']} | {sound} |")
            parent.append("")
        parent += ["### 跟读和引导问答", "", "| 题号 | 类型 | 示范／问句 | 目标句 | 中文提示 | 音频 |", "|---:|---|---|---|---|---|"]
        for q in sc["questions"]:
            parent.append(f"| {q['id']} | {q['type']} | {q.get('text', q.get('question'))} | {q.get('text', q.get('expected'))} | {q.get('hint', '')} | {media_link(q['audio'])} |")
        parent.append("")
    mapping += ["", "听力音频位于 `static/audio/listening/<课程号>/`，跟读示范和问句位于 `static/audio/speaking/<课程号>/`。逐段文件名及合成文本见本批音频清单。",
                "", "本批复练天气信息辨别、问答对应和主谓搭配。项目未提供本批可用的 formal 弱项交接摘要，复练用于巩固既有题型。", ""]
    return "\n".join(mapping), "\n".join(parent)


def main():
    pairs = [build(day) for day in META]
    listening, speaking = map(list, zip(*pairs))
    for module, courses, sanitizer in (("listening", listening, child_listening),
                                       ("speaking", speaking, child_speaking)):
        catalog = []
        for course in courses:
            json_write(ROOT / f"content/{module}/{course['course_id']}.json", course)
            child = sanitizer(course)
            json_write(DRAFT / f"child/{module}/{course['course_id']}.json", child)
            catalog.append(child_catalog_entry(course, child))
        json_write(DRAFT / f"child/{module}/catalog.json", catalog)
    json_write(DRAFT / "audio-generation-plan.json", audio_plan(listening, speaking))
    packs = [
        dict(lesson=day, pair_id=lc["pair_id"], study_pack=lc["study_pack"], textbook_scope=lc["scope"],
             planned_difficulty=META[day][2], listening_course_id=lc["course_id"], speaking_course_id=sc["course_id"])
        for day, (lc, sc) in zip(META, pairs)
    ]
    json_write(DRAFT / "study-packs.json", dict(weekly_batch_id="4A-T1-W01", publication_status="formal",
                                                visible=True, authority_note="父JSON为唯一活动源", study_packs=packs))
    for suffix, body in zip(("教材与课程映射.md", "家长版答案原文.md"), documents(pairs)):
        Path(str(PREFIX) + suffix).write_text(body, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
