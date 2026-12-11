# -*- coding: utf-8 -*-
"""Build Unit 9 D51–D55 from original exercises grounded in B011."""
from pathlib import Path
from random import Random

from build_4a_starter_courses import (
    a, word, sentence, response, dialogue, passage_statement, parent_note,
    json_write, child_listening, child_speaking, answer_text, transcript_text,
)
from build_4a_unit2_courses import SECTION_SPECS, make_section, child_catalog_entry
from build_4a_unit1_unit2_review_courses import audio_plan

ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT / "content/drafts/4A-T1-W01-UNIT9"
PREFIX = ROOT / "docs/course-batches/2026-12-11-4A-Unit9-D51-D55"
META = {
    51: ("钟表和日常时间", "p71-p73", "L1", 12, 10, [2, 2, 2, 2, 3], "区分时针和分针，听辨整点、半点和差十分，将报时与起床、午饭、回家配对。"),
    52: ("新年通话", "p71-p74", "L1", 14, 10, [2, 2, 2, 2, 3], "从新年电话里听出人物、地点、当地时间和正在做的事，并分角色复述。"),
    53: ("换一种方式报时", "p71-p75", "L2", 17, 12, [2, 2, 2, 2, 3], "区分 half past 和 to、noon 和 midnight，用完整句对照时间和地点。"),
    54: ("时间是什么", "p71-p77", "L2", 21, 12, [1, 2, 2, 2, 3], "从时间的自述中区分时间单位、昼夜、季节和过去与现在，练读 question 的 qu。"),
    55: ("时间棋盘综合", "p71-p78", "L3", 25, 12, [1, 1, 2, 2, 3], "结合棋盘指令、钟面线索、电子钟和短文信息，报时并用英语说明判断依据。"),
}
SOURCES = {
    51: "p72 Topic words 与报时问答；p73 Chant time 的 7:00／起床、11:30／午饭、3:50／回家。",
    52: "p74 Talking time 的问候与通话细节；p72–73 的报时结构用于复练。",
    53: "p75 C 部分的上海午夜电话示例与 Find the rule 的 noon、half past one、five to eight；p74 对应跨国报时语境。",
    54: "p76 Reading time 的时间单位及看不见时间；p77 的昼夜、季节、then／now、Sound 和角色朗读。",
    55: "p78 Project 的第 3、4、5、14、15、20 格和 B 部分提问；p73 的 half past eleven 在报时题中复现。",
}
DATA = {
    51: {
        "words": [
            ("hour hand", "minute hand|hour hand|time", 1),
            ("minute hand", "hour hand|time|minute hand", 2),
            ("half past eleven", "half past eleven|eleven o’clock|seven o’clock", 0),
            ("ten to four", "four o’clock|ten to four|half past eleven", 1),
        ],
        "sentences": [
            ("It’s seven o’clock. Time to get up.", "It’s seven o’clock. Time to get up.", True),
            ("It’s half past eleven. Time to go home.", "It’s half past eleven. Time to have lunch.", False),
            ("It’s ten to four. Time to go home.", "It’s ten to four. Time to go home.", True),
            ("Look at the minute hand.", "Look at the hour hand.", False),
        ],
        "responses": [
            ("Which answer means seven exactly?", "It’s seven o’clock.|It’s eleven o’clock.|It’s ten to four.", 0),
            ("Which hand shows the minutes?", "The hour hand.|The minute hand.|Both hands.", 1),
            ("In the chant, when is it time to have lunch?", "At seven o’clock.|At ten to four.|At half past eleven.", 2),
            ("In the chant, what is it time to do at ten to four?", "Go home.|Get up.|Have lunch.", 0),
        ],
        "dialogues": [
            (["What time is it?", "It’s seven o’clock. Time to get up."], "What is it time to do?", "Get up.|Go home.|Have lunch.", 0),
            (["Is it eleven o’clock?", "No, it’s half past eleven."], "What time is it?", "11:00|11:30|7:00", 1),
            (["Is it time to go home?", "Yes. It’s ten to four."], "What time is it?", "4:10|4:00|3:50", 2),
            (["Which hand are you looking at?", "I’m looking at the minute hand."], "Which hand is the speaker looking at?", "The minute hand.|The hour hand.|Both hands.", 0),
        ],
        "passage": "Look at the clock. It has an hour hand and a minute hand. In the chant, I get up at seven o’clock. I have lunch at half past eleven. I go home at ten to four. The clock helps me tell the time.",
        "statements": [
            ("The clock has an hour hand and a minute hand.", True),
            ("The speaker gets up at eleven o’clock.", False),
            ("The speaker has lunch at half past eleven.", True),
            ("The speaker goes home at four o’clock.", False),
        ],
        "repeat": [
            "Look at the hour hand.", "Look at the minute hand.", "What time is it?",
            "It’s seven o’clock.", "It’s half past eleven.", "It’s ten to four.",
        ],
        "qa": [
            ("The clock says seven. What time is it?", "It’s seven o’clock.", "现在是七点整。"),
            ("The clock says eleven thirty. What time is it?", "It’s half past eleven.", "现在是十一点半。"),
            ("The clock says three fifty. What time is it?", "It’s ten to four.", "现在差十分四点。"),
            ("In the chant, what do you do at half past eleven?", "I have lunch at half past eleven.", "我十一点半吃午饭。"),
        ],
    },
    52: {
        "words": [
            ("in the morning", "in the morning|in the evening|at night", 0),
            ("family dinner", "family lunch|family dinner|New Year’s party", 1),
            ("New Year’s party", "family dinner|New Year’s Day|New Year’s party", 2),
            ("time difference", "time difference|minute hand|family dinner", 0),
        ],
        "sentences": [
            ("Shenshen is talking with Lily.", "Shenshen is talking with Lily.", True),
            ("It’s seven o’clock in the morning in Shanghai.", "It’s seven o’clock in the evening in Shanghai.", False),
            ("I’m waiting for the New Year’s party.", "I’m waiting for the New Year’s party.", True),
            ("New Year’s Day comes earlier in the UK.", "New Year’s Day comes earlier in China.", False),
        ],
        "responses": [
            ("Where is Shenshen during the call?", "In Shanghai.|In the UK.|On the moon.", 0),
            ("What is Shenshen’s family having?", "Breakfast.|Dinner.|Lunch.", 1),
            ("What does Lily say when Shenshen says good evening?", "Good night!|Good evening!|Good morning!", 2),
            ("What time is it in the UK in the dialogue?", "Eleven in the morning.|Seven in the evening.|Eleven in the evening.", 0),
        ],
        "dialogues": [
            (["Good evening, Lily.", "Good morning, Shenshen."], "Who says good morning?", "Lily.|Shenshen.|Both speakers.", 0),
            (["It’s seven o’clock in the evening in Shanghai.", "What are you doing?", "We’re having a family dinner."], "What is the family doing?", "Having breakfast.|Having dinner.|Going home.", 1),
            (["What time is it in the UK?", "It’s eleven o’clock in the morning. I’m waiting for the party."], "Which time does the answer give?", "7 p.m.|11 p.m.|11 a.m.", 2),
            (["It’s evening here in China.", "It’s still morning here in the UK."], "What explains the different greetings?", "The places have different local times.|Both speakers are in Shanghai.|Both speakers are seeing the same local time.", 0),
        ],
        "passage": "Shenshen and Lily are on the phone. It’s seven in the evening in Shanghai. Shenshen is having a family dinner. In the UK, it’s eleven in the morning. Lily is waiting for a New Year’s party. They wish each other a happy New Year.",
        "statements": [
            ("Shenshen is in the UK.", False), ("Lily is waiting for a party.", True),
            ("The time in Shanghai is seven in the evening.", True), ("Both speakers say it is morning where they are.", False),
        ],
        "repeat": [
            "Good evening, Lily.", "Good morning, Shenshen.", "We are having a family dinner.",
            "What time is it in the UK?", "I’m waiting for the New Year’s party.", "Happy New Year, Shenshen!",
        ],
        "qa": [
            ("Where is Shenshen during the call?", "Shenshen is in Shanghai.", "Shenshen 在上海。"),
            ("What is Shenshen’s family doing?", "They are having dinner.", "他们正在吃晚饭。"),
            ("What time is it in the UK in the dialogue?", "It’s eleven o’clock in the morning.", "现在是上午十一点整。"),
            ("Act as Lily. What are you waiting for?", "I’m waiting for the New Year’s party.", "我正在等新年派对。"),
        ],
    },
    53: {
        "words": [
            ("twelve noon", "twelve noon|twelve midnight|eleven o’clock", 0),
            ("twelve midnight", "twelve noon|twelve midnight|half past one", 1),
            ("half past one", "five to eight|one o’clock|half past one", 2),
            ("five to eight", "five to eight|five past eight|eight o’clock", 0),
        ],
        "sentences": [
            ("It’s half past one.", "It’s half past one.", True),
            ("It’s five past eight.", "It’s five to eight.", False),
            ("It’s twelve midnight in Shanghai.", "It’s twelve midnight in Shanghai.", True),
            ("Shenshen is having lunch at midnight.", "Shenshen is making a phone call at midnight.", False),
        ],
        "responses": [
            ("Which clock shows half past one?", "1:30|1:00|12:30", 0),
            ("Which clock shows five to eight?", "8:05|7:55|8:00", 1),
            ("Which phrase means twelve in the middle of the day?", "Twelve midnight.|Eleven o’clock.|Twelve noon.", 2),
            ("In the midnight example, what is Shenshen doing?", "Making a phone call.|Eating lunch.|Starting school.", 0),
        ],
        "dialogues": [
            (["What time is it in the UK?", "It’s twelve noon."], "What part of the day is it?", "The middle of the day.|Midnight.|Early morning.", 0),
            (["Is it eight o’clock?", "Almost. It’s five to eight."], "How many minutes until eight?", "Three.|Five.|Ten.", 1),
            (["What time is it?", "It’s half past one."], "What time does the digital clock show?", "1:00|12:30|1:30", 2),
            (["Is it twelve noon in Shanghai in this example?", "No, it’s twelve midnight. Shenshen is making a phone call."], "What time is it in the example?", "Twelve midnight.|Twelve noon.|Seven in the evening.", 0),
        ],
        "passage": "Here are three time cards. The first says half past one. The second says five to eight. The last says twelve midnight. The last card is for Shenshen in Shanghai. Shenshen is making a phone call. Time may be different in different countries.",
        "statements": [
            ("The first card shows one thirty.", True), ("The second card shows eight oh five.", False),
            ("The last card shows twelve noon.", False), ("The last card is about a phone call in Shanghai.", True),
        ],
        "repeat": [
            "It’s twelve noon.", "It’s twelve midnight in Shanghai.", "Shenshen is making a phone call.",
            "It’s half past one.", "It’s five to eight.", "Time may be different in different countries.",
        ],
        "qa": [
            ("Say one thirty using half past.", "It’s half past one.", "现在是一点半。"),
            ("Say seven fifty-five using to.", "It’s five to eight.", "现在差五分八点。"),
            ("What do we call twelve in the middle of the day?", "It’s twelve noon.", "现在是正午十二点。"),
            ("In the midnight example, what time is it in Shanghai?", "It’s twelve midnight in Shanghai.", "上海现在是午夜十二点。"),
            ("In the midnight example, what is Shenshen doing?", "Shenshen is making a phone call.", "Shenshen 正在打电话。"),
            ("Do clocks in different countries always show the same time?", "No, time may be different in different countries.", "不，不同国家的时间可能不同。"),
        ],
    },
    54: {
        "words": [
            ("minutes", "minutes|months|seasons", 0), ("hours", "days|hours|weeks", 1),
            ("then and now", "night and day|spring and summer|then and now", 2),
            ("the Earth and the moon", "the Earth and the moon|the Earth and the sun|Shanghai and the UK", 0),
            ("question", "question|season|difference", 0),
        ],
        "sentences": [
            ("People ask me a question.", "People ask me a question.", True),
            ("You can see me.", "You can’t see me.", False),
            ("I’m with you all the time.", "I’m with you all the time.", True),
            ("I’m the same on the Earth and on the moon.", "I’m different on the Earth and on the moon.", False),
            ("I can be night for someone and day for others.", "I can be night for someone and day for others.", True),
        ],
        "responses": [
            ("Who is speaking in What is time?", "Time.|The moon.|A child.", 0),
            ("Which answer names two units of time?", "Day and night.|Minutes and hours.|Spring and summer.", 1),
            ("Which group names the four seasons?", "Minutes, hours, days and weeks.|Morning, noon, evening and night.|Spring, summer, autumn and winter.", 2),
            ("Which word means the present time?", "Now.|Then.|Night.", 0),
            ("Can you see time, according to the reading?", "Yes, it is a hand on the clock.|No, you can’t see it.|Yes, it is the moon.", 1),
        ],
        "dialogues": [
            (["Who are you?", "I am time. You can’t see me."], "Who answers the question?", "Time.|The hour hand.|A season.", 0),
            (["Is it always night for everyone at the same time?", "No. It can be night for someone and day for others."], "What can it be for others when it is night for someone?", "Always winter.|Day.|Always night.", 1),
            (["Can time be spring?", "Yes. It can also be summer, autumn and winter."], "What is this dialogue about?", "Clock hands.|Meals.|Seasons.", 2),
            (["What question do people ask you?", "They ask me: What is time?"], "Which question do they ask?", "What is time?|What time is lunch?|Where is the moon?", 0),
            (["Are you only in the past?", "No. I am then and now."], "Which word refers to the present?", "Then.|Now.|Winter.", 1),
        ],
        "passage": "Time speaks to us in the reading. People use minutes, hours, days and weeks to talk about time. Time says you can’t see it, but it is always with you. It can be day for some people and night for others. It can be the four seasons. It can be then and now.",
        "statements": [
            ("The passage mentions minutes and hours.", True), ("The passage says you can see time.", False),
            ("It can be day for some and night for others.", True), ("The passage names only summer.", False),
            ("Time can be both then and now.", True),
        ],
        "repeat": [
            "I am time.", "Many people ask me a question.", "You can’t see me.",
            "I am always with you.", "I can be night for someone and day for others.", "I am spring, summer, autumn and winter.",
        ],
        "qa": [
            ("Act as time. Who are you?", "I am time.", "我是时间。"),
            ("Name two short units from the reading.", "People use minutes and hours.", "人们用分钟和小时来表示时间。"),
            ("Can we see time in the reading?", "No, we can’t see time.", "不，我们看不见时间。"),
            ("Act as time. Are you with us?", "I am always with you.", "我一直与你们同在。"),
            ("Which seasons can time be?", "It can be spring, summer, autumn and winter.", "它可以是春、夏、秋、冬。"),
            ("What question do people ask time?", "They ask, What is time?", "他们问：时间是什么？"),
        ],
    },
    55: {
        "words": [
            ("a board game", "a board game|a phone call|a family dinner", 0),
            ("go back to nine", "go to six|go back to nine|go to eighteen", 1),
            ("seven twenty", "seven twelve|seven thirty|seven twenty", 2),
            ("the hour hand points to four", "the hour hand points to four|the minute hand points to four|the hour hand points to twelve", 0),
            ("finish", "start|finish|go back", 1),
        ],
        "sentences": [
            ("Go to six.", "Go to six.", True),
            ("Go back to six.", "Go back to nine.", False),
            ("It’s seven twenty.", "It’s seven twenty.", True),
            ("The minute hand points to four.", "The minute hand points to twelve.", False),
            ("I can play the game with my friends.", "I can play the game with my friends.", True),
        ],
        "responses": [
            ("What time does seven twenty mean?", "7:20|7:02|7:12", 0),
            ("The hour hand points to four. The minute hand points to twelve. What time is it?", "Twelve twenty.|Four o’clock.|Twelve o’clock.", 1),
            ("The board says go back to nine. Where do you move?", "Square six.|Square eighteen.|Square nine.", 2),
            ("What is the last square called?", "Finish.|Start.|Go back.", 0),
            ("Which clock can show half past eleven?", "11:00|11:30|11:05", 1),
        ],
        "dialogues": [
            (["The digital clock on this square says seven twenty.", "I’ll say the time."], "Which digital time did you hear?", "7:20|7:02|7:12", 0),
            (["The hour hand is at four.", "The minute hand is at twelve."], "What time do both hands show?", "Twelve twenty.|Four o’clock.|Twelve o’clock.", 1),
            (["I’m on square fifteen.", "It says go back to nine."], "Where should the player move?", "To square fifteen.|To square six.|To square nine.", 2),
            (["My square says go to eighteen.", "Mine says go to six."], "Where does the first player go?", "To eighteen.|To six.|To nine.", 0),
            (["Where can you see what time it is?", "On the clock in our classroom."], "Where does the second speaker look?", "At the family dinner.|At the classroom clock.|At the party.", 1),
        ],
        "passage": "We play a board game about time. On one square, a digital clock shows seven twenty. On the next square, the hour hand is at four and the minute hand is at twelve. We say four o’clock. One square tells us to go back to nine. We finish at square twenty.",
        "statements": [
            ("The game is about time.", True), ("The digital clock shows seven twelve.", False),
            ("On the clock with hands, the minute hand is at twelve.", True),
            ("One square says to go back to nine.", True), ("Square eighteen is the finish.", False),
        ],
        "repeat": [
            "I can play a board game about time.", "The hour hand points to four.",
            "The minute hand points to twelve.", "It’s four o’clock.",
            "It’s seven twenty.", "Go back to nine.",
        ],
        "qa": [
            ("The digital clock says seven twenty. What time is it?", "It’s seven twenty.", "现在是七点二十分。"),
            ("The hour hand is at four. The minute hand is at twelve. What time is it?", "It’s four o’clock.", "现在是四点整。"),
            ("When the clock shows four o’clock, which hand points to twelve?", "The minute hand points to twelve.", "分针指向十二。"),
            ("Your square says go back to nine. Where do you go?", "I go back to square nine.", "我退回第九格。"),
            ("Where can you see what time it is? Think of a clock.", "I can see it on a clock.", "我可以在钟上看到时间。"),
            ("What kind of game can you play with friends in this project?", "I can play a board game about time.", "我可以玩一个关于时间的棋盘游戏。"),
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
        "words": [word(text, opts.split("|"), answer, tag("时间词汇辨别", i == 0))
                  for i, (text, opts, answer) in enumerate(data["words"])],
        "sentences": [sentence(display, heard, "same" if same else "different", tag("信息对应", i == 0))
                      for i, (display, heard, same) in enumerate(data["sentences"])],
        "responses": [response(prompt, opts.split("|"), answer, tag("句型与问答对应", i == 0))
                      for i, (prompt, opts, answer) in enumerate(data["responses"])],
        "dialogues": [dialogue([["f" if i % 2 == 0 else "m", text] for i, text in enumerate(clips)],
                               question, opts.split("|"), answer, tag("时间情境与细节", i == 0))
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
                  week=11, day=day-50, scope=f"4A Unit 9 {pages}", difficulty=difficulty)
    count = sum(len(section["questions"]) for section in sections)
    listening = dict(common, course_id=cid, title=f"四上·第{day}课｜Unit 9 {title}（听力）",
                     course_type="weekly_test" if day == 55 else "training", est_minutes=lmins,
                     scoring={"per_question": 100//count, "total": 100},
                     test_audio=f"static/audio/listening/{cid}/hello.mp3",
                     test_transcript=[["n", "Hello! Can you hear me? Let us begin."]], sections=sections)
    qs = [dict(type="repeat", text=text, tag=tag("教材句型跟读")) for text in data["repeat"]]
    qs += [dict(type="qa", question=q, expected=expected, hint=f"用完整句回答：{hint}",
                tag=tag("引导问答与信息对应", i in (0, 1)))
           for i, (q, expected, hint) in enumerate(data["qa"])]
    for i, q in enumerate(qs, 1):
        q.update(id=i, audio=f"static/audio/speaking/S{pair}/q{i:02d}.mp3", parent_note=parent_note(q["tag"]))
    speaking = dict(common, course_id="S"+pair, title=f"四上·第{day}课｜Unit 9 {title}（口语）",
                    course_type="weekly_review" if day == 55 else "training", est_minutes=smins,
                    preview_first_demo=True, questions=qs)
    return listening, speaking


def documents(pairs):
    def media_link(repo_path, label=None):
        return f"[{label or Path(repo_path).name}](../../{repo_path})"

    mapping = ["# Unit 9 D51–D55 教材与课程映射", "",
               "使用确认版 4A B011 p71–78。配对听力与口语共用教材页段。",
               "", "| 课次 | 教材范围 | 听力／口语题数 | 学习目标 | 题源 |", "|---|---|---:|---|---|"]
    parent = ["# Unit 9 D51–D55 家长版答案与原文", "", "听力原文为依据确认版教材编写的练习。", ""]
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
                "", "本批复练时间信息辨别、问答对应和主谓搭配。项目未提供本批可用的 formal 弱项交接摘要，复练用于巩固既有题型。", ""]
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
