# -*- coding: utf-8 -*-
"""Build Unit 7 D41–D45 from original exercises grounded in B009."""
from pathlib import Path
from random import Random

from build_4a_starter_courses import (
    a, c, word, sentence, response, dialogue, passage_statement, parent_note,
    json_write, child_listening, child_speaking, answer_text, transcript_text,
)
from build_4a_unit2_courses import SECTION_SPECS, make_section, child_catalog_entry
from build_4a_unit1_unit2_review_courses import audio_plan

ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT / "content/drafts/4A-T1-W01-UNIT7"
PREFIX = ROOT / "docs/course-batches/2026-11-30-4A-Unit7-D41-D45"
META = {
    41: ("早餐菜单", "p55-p57", "L1", 12, 10, [2, 2, 2, 2, 3]),
    42: ("最爱的早餐", "p55-p59", "L1", 14, 10, [2, 2, 2, 2, 3]),
    43: ("早餐频率问答", "p55-p59", "L2", 17, 12, [2, 2, 2, 2, 3]),
    44: ("最棒的早餐故事", "p55-p61", "L2", 21, 12, [1, 2, 2, 2, 3]),
    45: ("健康早餐调查与综合", "p55-p62", "L3", 25, 12, [1, 1, 2, 2, 3]),
}
DATA = {
    41: {
        "words": [("breakfast", "bread|breakfast|banana", 1), ("juice", "milk|bread|juice", 2), ("banana", "banana|orange|apple", 0), ("soya milk", "orange juice|soya milk|milk", 1)],
        "sentences": [
            ("I have bread for breakfast.", "I have bread for breakfast.", True),
            ("I would like some milk.", "I would like some juice.", False),
            ("There are bananas on the menu.", "There are bananas on the menu.", True),
            ("I would like noodles for breakfast.", "I would like sandwiches for breakfast.", False),
        ],
        "responses": [
            ("What would you like to drink for breakfast?", "Some milk, please.|Some bread, please.|Some eggs, please.", 0),
            ("What fruit would you like?", "Some noodles, please.|A banana, please.|Some soya milk, please.", 1),
            ("Would you like some orange juice?", "I have a sandwich.|It is a menu.|Yes, please.", 2),
            ("What would you like to eat for breakfast?", "Some bread, please.|Some milk, please.|Some juice, please.", 0),
        ],
        "dialogues": [
            (["What would you like for breakfast?", "I would like bread and milk."], "What would the second speaker like to drink?", "Milk.|Orange juice.|Soya milk.", 0),
            (["Would you like an apple?", "No, thank you. I would like a banana."], "What fruit would the second speaker like?", "An apple.|A banana.|An orange.", 1),
            (["I would like noodles for breakfast. How about you?", "I would like eggs and bread."], "What would the second speaker like to eat?", "Noodles and eggs.|Bread and bananas.|Eggs and bread.", 2),
            (["What drinks are on the menu?", "Orange juice, milk and soya milk.", "I would like soya milk, please."], "Which drink does the first speaker choose?", "Soya milk.|Milk.|Orange juice.", 0),
        ],
        "passage": "Two friends look at a breakfast menu. There are noodles, eggs, bread and sandwiches. There are three drinks: orange juice, milk and soya milk. One friend would like bread and milk. The other would like noodles and orange juice. Both friends would like a banana.",
        "statements": [("The friends look at a breakfast menu.", True), ("The menu has only one drink.", False), ("One friend would like bread and milk.", True), ("Both friends would like an apple.", False)],
        "repeat": ["I have breakfast every day.", "I would like bread for breakfast.", "I would like some orange juice.", "There are eggs on the menu.", "I would like a banana.", "How about you?"],
        "qa": [
            ("What would you like to eat for breakfast?", "I would like bread for breakfast.", "我早餐想吃面包。"),
            ("What would you like to drink?", "I would like some milk.", "我想喝一些牛奶。"),
            ("What fruit would you like?", "I would like a banana.", "我想要一根香蕉。"),
            ("What drinks are on the menu?", "The drinks are milk, orange juice and soya milk.", "饮品是牛奶、橙汁和豆浆。"),
        ],
    },
    42: {
        "words": [("a sandwich", "a sandwich|some noodles|an egg", 0), ("healthy", "sweet|healthy|easy", 1), ("easy to make", "good to eat|nice to drink|easy to make", 2), ("vegetables and meat", "vegetables and meat|bread and milk|apples and oranges", 0)],
        "sentences": [
            ("James is making a sandwich.", "James is making a sandwich.", True),
            ("Sandwiches are Shenshen's favourite breakfast.", "Sandwiches are James's favourite breakfast.", False),
            ("Shenshen likes baozi.", "Shenshen likes baozi.", True),
            ("James has sandwiches every day.", "James has sandwiches twice or three times a week.", False),
        ],
        "responses": [
            ("What is James making?", "He is making a sandwich.|He is drinking milk.|He is eating noodles.", 0),
            ("What is Shenshen's favourite breakfast?", "Sandwiches.|Baozi.|Bread.", 1),
            ("Why does James like sandwiches?", "They have many fruits.|They are hard to make.|They are healthy and easy to make.", 2),
            ("What is in Shenshen's favourite baozi?", "Vegetables and meat.|Milk and juice.|Apples and oranges.", 0),
        ],
        "dialogues": [
            (["Hi, James. Is that a sandwich?", "Yes, I am making a sandwich. It is my favourite breakfast."], "What is James doing now?", "Making a sandwich.|Making baozi.|Drinking soya milk.", 0),
            (["How often do you have sandwiches, James?", "Twice or three times a week."], "How often does James have sandwiches?", "Every day.|Twice or three times a week.|Once a week.", 1),
            (["Why do you like sandwiches, James?", "They are healthy and easy to make."], "Why does James like sandwiches?", "They are sweet fruits.|They have orange juice.|They are healthy and easy to make.", 2),
            (["Baozi is my favourite breakfast.", "What is in it?", "There are vegetables and meat in it."], "What is in the baozi?", "Vegetables and meat.|Eggs and bread.|Apples and bananas.", 0),
        ],
        "passage": "Shenshen is making a video call with James. James is making a sandwich. Sandwiches are his favourite breakfast. He has them twice or three times a week. He thinks they are healthy and easy to make. Shenshen likes baozi best. There are vegetables and meat in his favourite baozi. They talk about their favourite breakfasts.",
        "statements": [("Shenshen is making a video call with James.", True), ("James is making noodles.", False), ("James likes sandwiches because they are healthy and easy to make.", True), ("Shenshen's favourite breakfast is bread.", False)],
        "repeat": ["James is making a sandwich.", "It is his favourite breakfast.", "Sandwiches are easy to make.", "He has sandwiches twice or three times a week.", "Baozi is my favourite breakfast.", "There are vegetables and meat in them."],
        "qa": [
            ("What is James making?", "He is making a sandwich.", "他正在做一个三明治。"),
            ("How often does James have sandwiches?", "He has sandwiches twice or three times a week.", "他每周吃两三次三明治。"),
            ("Why does James like sandwiches?", "They are healthy and easy to make.", "它们健康又容易做。"),
            ("What is Shenshen's favourite breakfast?", "His favourite breakfast is baozi.", "他最喜欢的早餐是包子。"),
        ],
    },
    43: {
        "words": [("once a week", "once a week|twice a week|every day", 0), ("twice a week", "three times a week|twice a week|once a week", 1), ("three times a week", "every day|once a week|three times a week", 2), ("every day", "every day|twice a week|once a week", 0)],
        "sentences": [
            ("I eat bread once a week.", "I eat bread once a week.", True),
            ("She drinks milk twice a week.", "She drinks milk every day.", False),
            ("He has sandwiches three times a week.", "He has sandwiches three times a week.", True),
            ("I drink soya milk every day.", "I drink soya milk once or twice a week.", False),
        ],
        "responses": [
            ("How often do you drink soya milk?", "Once or twice a week.|I like soya milk.|I drink it for breakfast.", 0),
            ("How often does James eat bread for breakfast?", "Bread is easy to eat.|Once or twice a week.|He is making a sandwich.", 1),
            ("She drinks milk every day. Which question asks about how often?", "What does she drink?|Why does she drink milk?|How often does she drink milk?", 2),
            ("How often do you have sandwiches?", "Twice or three times a week.|They are easy to make.|I have a sandwich.", 0),
        ],
        "dialogues": [
            (["Do you have bread for breakfast every day?", "No. I have it once a week."], "How often does the second speaker have bread?", "Once a week.|Twice a week.|Every day.", 0),
            (["My sister drinks milk every day.", "How often do you drink milk?", "Twice a week."], "How often does the first speaker's sister drink milk?", "Once a week.|Every day.|Twice a week.", 1),
            (["How often do you have sandwiches?", "Three times a week. How about you?", "Once a week."], "How often does the second speaker have sandwiches?", "Once a week.|Twice a week.|Three times a week.", 2),
            (["How often does your brother drink soya milk?", "He drinks it twice a week. I drink it every day."], "How often does the brother drink soya milk?", "Twice a week.|Every day.|Three times a week.", 0),
        ],
        "passage": "In this breakfast survey, one child eats bread once a week and drinks milk every day. The child's brother has sandwiches three times a week. He drinks soya milk twice a week. They both like bananas, but only the first child has a banana every day.",
        "statements": [("The first child eats bread once a week.", True), ("The first child drinks milk twice a week.", False), ("The brother has sandwiches three times a week.", True), ("Both children have a banana every day.", False)],
        "repeat": ["How often do you have sandwiches?", "I have sandwiches twice a week.", "How often does James eat bread?", "He eats bread once or twice a week.", "She drinks milk every day.", "He drinks soya milk three times a week."],
        "qa": [
            ("How often do you eat bread?", "I eat bread once a week.", "我每周吃一次面包。"),
            ("How often do you drink milk?", "I drink milk every day.", "我每天喝牛奶。"),
            ("How often does she have sandwiches?", "She has sandwiches twice a week.", "她每周吃两次三明治。"),
            ("How often does he drink soya milk?", "He drinks soya milk three times a week.", "他每周喝三次豆浆。"),
            ("What can you ask to find out how often someone drinks milk?", "How often do you drink milk?", "你多久喝一次牛奶？"),
            ("How often does James eat bread for breakfast?", "He eats bread once or twice a week.", "他每周吃一两次面包。"),
        ],
    },
    44: {
        "words": [("energy", "energy|breakfast|vitamins", 0), ("protein", "fruit|protein|juice", 1), ("vegetable protein", "orange juice|vitamin D|vegetable protein", 2), ("vitamins", "vitamins|sandwiches|vegetables", 0), ("the best breakfast", "a sweet banana|the best breakfast|a healthy drink", 1)],
        "sentences": [
            ("Mr Baozi and Ms Shaomai give people energy.", "Mr Baozi and Ms Shaomai give people energy.", True),
            ("Ms Egg has a lot of protein and vitamin D.", "Ms Egg has a lot of protein and vitamin D.", True),
            ("Miss Soya Milk has a lot of vitamin D.", "Miss Soya Milk has a lot of vegetable protein.", False),
            ("The fruits have many kinds of vitamins.", "The fruits have many kinds of vitamins.", True),
            ("Only Ms Egg is the best breakfast.", "All of the foods are the best breakfasts.", False),
        ],
        "responses": [
            ("What do Mr Baozi and Ms Shaomai give people in the story?", "Energy.|Orange juice.|A menu.", 0),
            ("What does Ms Egg have?", "Only vegetable protein.|Protein and vitamin D.|Orange juice and milk.", 1),
            ("What does Miss Soya Milk have a lot of?", "Vitamin D.|Meat.|Vegetable protein.", 2),
            ("Why do the fruits think they are good breakfasts?", "They have many kinds of vitamins.|They make sandwiches.|They drink milk every day.", 0),
            ("What does the voice say at the end of the story?", "Only Ms Egg is the best.|All of you are the best.|No food is good for breakfast.", 1),
        ],
        "dialogues": [
            (["We give people energy. They like us.", "You are Mr Baozi and Ms Shaomai!"], "Who gives people energy in this part of the story?", "Mr Baozi and Ms Shaomai.|Ms Egg and the fruits.|Miss Soya Milk and Ms Egg.", 0),
            (["I have a lot of protein and vitamin D.", "You must be Ms Egg. You help children grow."], "Who helps children grow in this dialogue?", "Mr Baozi.|Ms Egg.|Miss Soya Milk.", 1),
            (["I have a lot of vegetable protein.", "You are Miss Soya Milk. People need it."], "What does Miss Soya Milk have?", "Many kinds of fruit.|Meat and vegetables.|Vegetable protein.", 2),
            (["We are sweet and have many kinds of vitamins.", "You are the fruits in the story."], "What do the fruits have?", "Many kinds of vitamins.|Bread and milk.|Sandwiches and eggs.", 0),
            (["We all think we are the best breakfast.", "All of you are the best!"], "What does the last voice think?", "Only the fruits are the best.|All the foods are the best.|Only the drinks are the best.", 1),
        ],
        "passage": "In the story, the foods all think they are the best breakfast. Mr Baozi and Ms Shaomai say they give people energy. Ms Egg says she has protein and vitamin D and helps children grow. Miss Soya Milk says she has vegetable protein. The fruits say they are sweet and have many kinds of vitamins. A voice tells them that all of them are the best.",
        "statements": [("The foods all think they are the best breakfast.", True), ("Mr Baozi and Ms Shaomai give people energy.", True), ("Ms Egg says she has vegetable protein.", False), ("The fruits say they are sweet.", True), ("The voice says only one food is the best.", False)],
        "repeat": ["The foods all think they are the best breakfast.", "Baozi gives people energy.", "An egg has protein and vitamin D.", "Eggs help children grow.", "Soya milk has vegetable protein.", "Fruits have many kinds of vitamins."],
        "qa": [
            ("What does baozi give people in the story?", "Baozi gives people energy.", "包子给人们提供能量。"),
            ("What does Ms Egg have?", "She has protein and vitamin D.", "她有蛋白质和维生素D。"),
            ("Who does Ms Egg help?", "She helps children grow.", "她帮助孩子们成长。"),
            ("What does soya milk have?", "It has vegetable protein.", "它有植物蛋白。"),
            ("What do the fruits have?", "They have many kinds of vitamins.", "它们有多种维生素。"),
            ("What does the voice say to all the foods?", "All of you are the best.", "你们全都是最棒的。"),
        ],
    },
    45: {
        "words": [("a breakfast survey", "a breakfast survey|an autumn outing|a birthday party", 0), ("twice a week", "once a week|twice a week|three times a week", 1), ("every day", "twice a week|once a week|every day", 2), ("gives people energy", "gives people energy|makes a sandwich|drinks soya milk", 0), ("healthy breakfast", "colourful leaves|healthy breakfast|high kites", 1)],
        "sentences": [
            ("Judy has shaomai twice a week.", "Judy has shaomai twice a week.", True),
            ("Judy drinks milk once a week.", "Judy drinks milk every day.", False),
            ("Shaomai gives people energy.", "Shaomai gives people energy.", True),
            ("Milk has a lot of protein.", "Milk has a lot of protein.", True),
            ("The survey asks only about breakfast foods.", "The survey asks what people have, how often and why.", False),
        ],
        "responses": [
            ("What does Judy have twice a week in the survey?", "Shaomai.|Sandwiches.|Bread.", 0),
            ("How often does Judy drink milk?", "Once a week.|Every day.|Twice a week.", 1),
            ("Why does Judy say milk is healthy?", "It is easy to make.|It gives the menu colour.|It has a lot of protein.", 2),
            ("You want to know the food in someone's breakfast. What can you ask?", "What do you have for breakfast?|How often do you have breakfast?|Why is it healthy?", 0),
            ("You want to know the reason a food is healthy. What can you ask?", "What do you drink?|Why is it healthy?|How often do you eat it?", 1),
        ],
        "dialogues": [
            (["What do you have for breakfast, Judy?", "I have shaomai twice a week and milk every day."], "Which food does Judy have twice a week?", "Shaomai.|Bread.|Sandwiches.", 0),
            (["Why do you have shaomai for breakfast?", "It gives people energy."], "What reason does the second speaker give?", "It is easy to make.|It gives people energy.|It has orange juice.", 1),
            (["How often do you drink milk?", "Every day. It has a lot of protein."], "Which sentence reports the second speaker's habit?", "The speaker drinks milk once a week.|The speaker drinks milk twice a week.|The speaker drinks milk every day.", 2),
            (["Judy drinks milk every day.", "My brother drinks it twice a week."], "Who drinks milk more often?", "Judy.|The brother.|They both drink it every day.", 0),
            (["What do you have for breakfast?", "I have an egg and bread.", "How often do you have an egg?", "Every day."], "What does the second speaker have every day?", "A banana.|An egg.|A sandwich.", 1),
        ],
        "passage": "The class does a healthy breakfast survey. Judy has shaomai twice a week because it gives people energy. She drinks milk every day because it has a lot of protein. Another child has an egg and bread every day. The child says eggs help children grow. In their reports, the students say what people have, how often they have it and why it is healthy.",
        "statements": [("The class does a healthy breakfast survey.", True), ("Judy has shaomai every day.", False), ("Judy drinks milk every day.", True), ("The other child has an egg and bread every day.", True), ("The reports say nothing about how often people have the foods.", False)],
        "repeat": ["We do a healthy breakfast survey.", "Judy has shaomai twice a week.", "She drinks milk every day.", "Shaomai gives people energy.", "Milk has a lot of protein.", "How often does she drink milk?"],
        "qa": [
            ("What does Judy have twice a week?", "She has shaomai twice a week.", "她每周吃两次烧卖。"),
            ("How often does Judy drink milk?", "She drinks milk every day.", "她每天喝牛奶。"),
            ("Why does Judy have shaomai?", "It gives people energy.", "它给人们提供能量。"),
            ("Why does Judy say milk is healthy?", "It has a lot of protein.", "它有很多蛋白质。"),
            ("What can you ask to find out someone's breakfast foods?", "What do you have for breakfast?", "你早餐吃什么？"),
            ("What can you ask to find out how often someone drinks milk?", "How often do you drink milk?", "你多久喝一次牛奶？"),
        ],
    },
}


def build(day):
    title, pages, difficulty, lmins, smins, plays = META[day]
    data = DATA[day]
    pair = f"4A-T1-W01-D{day}"
    cid = "L" + pair

    def tag(focus, micro=False):
        return (c if micro else a)(pages, focus)

    groups = {
        "words": [word(text, opts.split("|"), answer, tag("早餐词汇辨别", i == 0))
                  for i, (text, opts, answer) in enumerate(data["words"])],
        "sentences": [sentence(display, heard, "same" if same else "different", tag("信息对应"))
                      for display, heard, same in data["sentences"]],
        "responses": [response(prompt, opts.split("|"), answer, tag("句型与问答对应", i == 0))
                      for i, (prompt, opts, answer) in enumerate(data["responses"])],
        "dialogues": [dialogue([["f" if i % 2 == 0 else "m", text] for i, text in enumerate(clips)],
                               question, opts.split("|"), answer, tag("早餐情境与细节"))
                      for clips, question, opts, answer in data["dialogues"]],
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
                  week=9, day=day-40, scope=f"4A Unit 7 {pages}", difficulty=difficulty)
    count = sum(len(section["questions"]) for section in sections)
    listening = dict(common, course_id=cid, title=f"四上·第{day}课｜Unit 7{title}（听力）",
                     course_type="weekly_test" if day == 45 else "training", est_minutes=lmins,
                     scoring={"per_question": 100//count, "total": 100},
                     test_audio=f"static/audio/listening/{cid}/hello.mp3",
                     test_transcript=[["n", "Hello! Can you hear me? Let us begin."]], sections=sections)
    qs = [dict(type="repeat", text=text, tag=tag("教材句型跟读")) for text in data["repeat"]]
    qs += [dict(type="qa", question=q, expected=expected, hint=f"用完整句回答：{hint}",
                tag=tag("引导问答与信息对应", i == 0))
           for i, (q, expected, hint) in enumerate(data["qa"])]
    for i, q in enumerate(qs, 1):
        q.update(id=i, audio=f"static/audio/speaking/S{pair}/q{i:02d}.mp3", parent_note=parent_note(q["tag"]))
    speaking = dict(common, course_id="S"+pair, title=f"四上·第{day}课｜Unit 7{title}（口语）",
                    course_type="weekly_review" if day == 45 else "training", est_minutes=smins, questions=qs)
    return listening, speaking


def documents(pairs):
    mapping = ["# Unit 7 D41–D45 教材与课程映射", "",
               "2026-11-30。使用确认版B009 p55–62。五组听力和口语同范围，按D34开放。",
               "", "| 课次 | 教材 | 听力／口语题数 | 内容 |", "|---|---|---:|---|"]
    parent = ["# Unit 7 D41–D45 家长版答案与原文", "", "听力原文为依据确认版教材编写的练习。", ""]
    for day, (lc, sc) in zip(META, pairs):
        title, pages, *_ = META[day]
        mapping.append(f"| D{day} | {pages} | {sum(len(s['questions']) for s in lc['sections'])}／{len(sc['questions'])} | {title} |")
        parent += [f"## D{day} {title}", "", f"教材范围 {pages}，配对 {lc['pair_id']}。", ""]
        for sec in lc["sections"]:
            parent += [f"### {sec['name']}（最多{sec['max_plays']}次）", ""]
            if sec.get("shared_audio"):
                parent += [sec["passage_transcript"][0][1], ""]
            parent += ["| 题号 | 原文／题干 | 答案 | 来源标签 |", "|---:|---|---|---|"]
            for q in sec["questions"]:
                parent.append(f"| {q['id']} | {transcript_text(q)} | {answer_text(q)} | {q['tag']} |")
            parent.append("")
        parent += ["### 跟读和引导问答", "", "| 题号 | 类型 | 示范／问句 | 目标句 | 中文提示 |", "|---:|---|---|---|---|"]
        for q in sc["questions"]:
            parent.append(f"| {q['id']} | {q['type']} | {q.get('text', q.get('question'))} | {q.get('text', q.get('expected'))} | {q.get('hint', '')} |")
        parent.append("")
    mapping += ["", "p55–57 早餐食物、饮品与菜单。p58–59 James 与 Shenshen 的早餐及 How often 问答。p60–61 早餐故事。p62 Judy 的健康早餐调查及综合。",
                "", "p56 缺原音轨的勾选题另编完整练习；p61 两份早餐的图片细节不猜测。营养表述按教材故事及调查范例复现。James 的三明治为每周两三次，面包为每周一两次；Judy 的烧卖为每周两次、牛奶为每天。其余自编调查情境均在题内明确给出。",
                "", "每课口语前6题跟读，后续为有完整中文目标提示的练习。C标签用于一般现在时、主谓和信息对应的滚动复习，未基于本批练习推断掌握。课程开放依据D34，学校实际授课进度另记。", ""]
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
