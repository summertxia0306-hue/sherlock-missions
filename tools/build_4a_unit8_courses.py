# -*- coding: utf-8 -*-
"""Build Unit 8 D46–D50 from original exercises grounded in B010."""
from pathlib import Path
from random import Random

from build_4a_starter_courses import (
    a, c, word, sentence, response, dialogue, passage_statement, parent_note,
    json_write, child_listening, child_speaking, answer_text, transcript_text,
)
from build_4a_unit2_courses import SECTION_SPECS, make_section, child_catalog_entry
from build_4a_unit1_unit2_review_courses import audio_plan

ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT / "content/drafts/4A-T1-W01-UNIT8"
PREFIX = ROOT / "docs/course-batches/2026-12-07-4A-Unit8-D46-D50"
META = {
    46: ("诚实的朋友", "p63-p65", "L1", 12, 10, [2, 2, 2, 2, 3]),
    47: ("现在就说实话", "p63-p67", "L1", 14, 10, [2, 2, 2, 2, 3]),
    48: ("我应该怎样做", "p63-p67", "L2", 17, 12, [2, 2, 2, 2, 3]),
    49: ("空花盆的故事", "p63-p69", "L2", 21, 12, [1, 2, 2, 2, 3]),
    50: ("诚信提示与综合", "p63-p70", "L3", 25, 12, [1, 1, 2, 2, 3]),
}
DATA = {
    46: {
        "words": [("honest", "honest|happy|healthy", 0), ("tell the truth", "keep your word|tell the truth|give things back", 1), ("keep her word", "tell a lie|give things back|keep her word", 2), ("give things back", "give things back|tell the truth|keep your word", 0)],
        "sentences": [
            ("My friend always keeps her word.", "My friend always keeps her word.", True),
            ("She gives things back every day.", "She gives things back on time.", False),
            ("My friend always tells the truth.", "My friend always tells the truth.", True),
            ("She always tells a lie.", "She never tells a lie.", False),
        ],
        "responses": [
            ("Your friend always tells the truth. What can you say about your friend?", "My friend is honest.|My friend tells lies.|My friend is a farmer.", 0),
            ("You promise to give a book back. What is the honest thing to do?", "Keep the book forever.|Give the book back on time.|Hide the book.", 1),
            ("What does an honest friend tell?", "A lie.|A menu.|The truth.", 2),
            ("Does the lovely friend in the song tell lies?", "No, she never tells a lie.|Yes, she always tells lies.|She gives a flower.", 0),
        ],
        "dialogues": [
            (["My friend always keeps her word.", "She is an honest friend."], "What does the friend always keep?", "Her word.|Her book.|Her pen.", 0),
            (["Here is your book. I said I would give it back today.", "Thank you. You keep your word."], "What does the first speaker give back?", "A doll.|A book.|A flower.", 1),
            (["My friend never tells a lie.", "That is good. An honest friend tells the truth."], "What does an honest friend tell?", "A story about breakfast.|A lie.|The truth.", 2),
            (["I have a lovely friend.", "What is your friend like?", "She tells the truth and gives things back on time."], "What is the friend like?", "Honest.|Angry.|Hungry.", 0),
        ],
        "passage": "I have a lovely friend. She always keeps her word. She gives things back on time. She always tells the truth and never tells a lie. I like my honest friend. We talk about what it means to be honest.",
        "statements": [("The speaker has a lovely friend.", True), ("The friend gives things back on time.", True), ("The friend never keeps her word.", False), ("The friend always tells lies.", False)],
        "repeat": ["I have a lovely friend.", "She always keeps her word.", "She gives things back on time.", "She always tells the truth.", "She never tells a lie.", "My friend is honest."],
        "qa": [
            ("What does your honest friend always tell?", "She always tells the truth.", "她总是说实话。"),
            ("What does your friend always keep?", "She always keeps her word.", "她总是信守承诺。"),
            ("What does your friend do with things she borrows?", "She gives things back on time.", "她按时归还物品。"),
            ("What is your friend like?", "My friend is honest.", "我的朋友很诚实。"),
        ],
    },
    47: {
        "words": [("a favourite doll", "a favourite doll|a blue kite|a small book", 0), ("left arm", "right arm|left arm|left leg", 1), ("tell her about it", "think about it|give it back|tell her about it", 2), ("right now", "right now|on time|three months later", 0)],
        "sentences": [
            ("Xiaopu is thinking about Xiaojiang's doll.", "Xiaopu is thinking about Xiaojiang's doll.", True),
            ("Xiaopu broke the doll's right arm.", "Xiaopu broke the doll's left arm.", False),
            ("Mum says Xiaopu should tell the truth now.", "Mum says Xiaopu should tell the truth now.", True),
            ("Mum says the right time is tomorrow.", "Mum says the right time is now.", False),
        ],
        "responses": [
            ("What happened to the doll in the dialogue?", "Xiaopu broke its left arm.|Xiaopu lost a book.|Mum gave it back.", 0),
            ("Why has Xiaopu not told Xiaojiang yet?", "Xiaopu is making breakfast.|Xiaopu worries that Xiaojiang may get angry.|Xiaopu is watering flowers.", 1),
            ("What does Mum think is the right time to tell Xiaojiang?", "Tomorrow.|Three months later.|Now.", 2),
            ("What should Xiaopu do now?", "Tell Xiaojiang about the doll.|Hide the doll.|Wait for a long time.", 0),
        ],
        "dialogues": [
            (["Are you all right, Xiaopu?", "No. I cannot stop thinking about Xiaojiang's favourite doll."], "What is Xiaopu thinking about?", "A doll.|A flower.|A book.", 0),
            (["What happened?", "I broke its left arm."], "Which part of the doll did Xiaopu break?", "Its right arm.|Its left arm.|Its left leg.", 1),
            (["Did you tell Xiaojiang about it?", "No. What if she gets angry?", "You should tell her about it."], "What is Xiaopu worried about?", "The breakfast menu.|The birthday party.|Xiaojiang getting angry.", 2),
            (["I am thinking about the right time to tell her.", "The right time is now."], "What advice does Mum give?", "Tell her now.|Tell her tomorrow.|Never tell her.", 0),
        ],
        "passage": "At breakfast, Xiaopu tells Mum about Xiaojiang's favourite doll. Xiaopu broke the doll's left arm. Xiaopu has not told Xiaojiang because she may get angry. Mum says Xiaopu should tell her about it. Xiaopu is thinking about the right time. Mum says the right time is now. Xiaopu agrees to tell her right now.",
        "statements": [("Xiaopu talks to Mum at breakfast.", True), ("Xiaopu broke the doll's right arm.", False), ("Xiaopu is worried that Xiaojiang may get angry.", True), ("Mum tells Xiaopu to wait until tomorrow.", False)],
        "repeat": ["I cannot stop thinking about the doll.", "I broke its left arm.", "You should tell her about it.", "I am thinking about the right time.", "The right time is now.", "I should tell her right now."],
        "qa": [
            ("Act as Xiaopu. What happened to the doll?", "I broke its left arm.", "我弄坏了它的左臂。"),
            ("What does Mum say Xiaopu should do?", "Xiaopu should tell her about it.", "小浦应该把这件事告诉她。"),
            ("What is the right time to tell the truth in this dialogue?", "The right time is now.", "合适的时间就是现在。"),
            ("Act as Xiaopu. What should you do now?", "I should tell her right now.", "我应该现在就告诉她。"),
        ],
    },
    48: {
        "words": [("should tell", "should tell|should tells|should telling", 0), ("should be", "should is|should be|should are", 1), ("tell the truth", "keep a book|give a gift|tell the truth", 2), ("be honest", "be honest|be hungry|be angry", 0)],
        "sentences": [
            ("We should tell the truth.", "We should tell the truth.", True),
            ("She should tells the truth.", "She should tell the truth.", False),
            ("Xiaopu should be honest.", "Xiaopu should be honest.", True),
            ("I should tell her tomorrow.", "I should tell her right now.", False),
        ],
        "responses": [
            ("What should we tell?", "We should tell the truth.|We should tell lies.|We should tell a menu.", 0),
            ("Which sentence gives good advice about being honest?", "She should tells the truth.|She should tell the truth.|She should telling the truth.", 1),
            ("Your friend is thinking about hiding the truth. What advice can you give?", "You should hides it.|You should wait forever.|You should be honest.", 2),
            ("Xiaopu has broken the doll. What should Xiaopu do?", "Tell Xiaojiang about it.|Say nothing about it.|Hide the doll.", 0),
        ],
        "dialogues": [
            (["I broke the doll's left arm.", "You should tell your friend about it."], "What should the first speaker do?", "Tell the friend about it.|Hide the doll.|Give a friend a gift.", 0),
            (["Should I tell her tomorrow?", "The right time is now."], "Which advice does the second speaker give?", "Wait until tomorrow.|Tell her now.|Never tell her.", 1),
            (["My friend always keeps her word.", "We should keep our word too."], "What should both speakers do?", "Tell a lie.|Keep the doll.|Keep their word.", 2),
            (["Should I be honest with my friend?", "Yes. You should tell the truth."], "What does the second speaker advise?", "Be honest.|Be angry.|Be quiet forever.", 0),
        ],
        "passage": "In our class, we talk about honest friends. A friend should tell the truth and keep promises. In the textbook dialogue, Xiaopu breaks a doll's arm and worries about telling Xiaojiang. Mum gives clear advice. Xiaopu should be honest and tell her right now. We should tell the truth too.",
        "statements": [("The class talks about honest friends.", True), ("An honest friend should tell lies.", False), ("Mum tells Xiaopu to be honest.", True), ("Mum says the right time is tomorrow.", False)],
        "repeat": ["We should tell the truth.", "I should be honest.", "You should tell her about it.", "She should keep her word.", "He should give things back.", "I should tell her right now."],
        "qa": [
            ("What should we tell?", "We should tell the truth.", "我们应该说实话。"),
            ("What advice can you give about being honest?", "You should be honest.", "你应该诚实。"),
            ("What should she keep?", "She should keep her word.", "她应该信守承诺。"),
            ("What should he do with things he borrows?", "He should give things back.", "他应该归还物品。"),
            ("Act as Xiaopu. What should you do right now?", "I should tell her right now.", "我应该现在就告诉她。"),
            ("What advice does Mum give about the doll?", "You should tell her about it.", "你应该把这件事告诉她。"),
        ],
    },
    49: {
        "words": [("an empty pot", "an empty pot|a lovely doll|a healthy breakfast", 0), ("a flower seed", "a tall tree|a flower seed|a broken arm", 1), ("three months", "three days|three weeks|three months", 2), ("boiled seeds", "boiled seeds|beautiful flowers|colourful leaves", 0), ("the winner", "the farmer|the winner|the worker", 1)],
        "sentences": [
            ("An old king gives every child a flower seed.", "An old king gives every child a flower seed.", True),
            ("The little boy waters the seed every day.", "The little boy waters the seed every day.", True),
            ("The little boy's seed grows into a beautiful flower.", "The little boy's seed does not grow.", False),
            ("The honest boy wins.", "The honest boy wins.", True),
            ("The king says the seeds can grow flowers.", "The king says the seeds are boiled.", False),
        ],
        "responses": [
            ("What does the old king give every child?", "A flower seed.|An empty doll.|A breakfast menu.", 0),
            ("How often does the little boy water the seed?", "Once a month.|Every day.|Never.", 1),
            ("What does the boy take to the king?", "A beautiful flower.|A new seed.|An empty pot.", 2),
            ("Why can no flowers grow from the king's seeds?", "The seeds are boiled.|The flowers are blue.|The pots are too big.", 0),
            ("Who wins in the end?", "The child with the biggest flower.|The honest boy with the empty pot.|The child with the most pots.", 1),
        ],
        "dialogues": [
            (["The old king gives every child a flower seed.", "He wants to see their flowers in three months."], "What does each child get?", "A flower seed.|A doll.|A book.", 0),
            (["I plant the seed and water it every day.", "Does it grow?", "No, it does not."], "What happens to the boy's seed?", "It becomes a tree.|It does not grow.|It becomes a big flower.", 1),
            (["All the other children have beautiful flowers.", "But the little boy's pot is empty."], "Whose pot is empty?", "The old king's pot.|All the children's pots.|The little boy's pot.", 2),
            (["The king says the boy is the winner.", "Why?", "The seeds are boiled. The boy is honest."], "Why is the boy the winner?", "He is honest.|He has the biggest flower.|He gives the king breakfast.", 0),
            (["The king smiles at the empty pot.", "People are surprised."], "How do people feel about the king's choice?", "They are hungry.|They are surprised.|They are tired.", 1),
        ],
        "passage": "An old king gives every child a flower seed. A little boy plants the seed in his pot and waters it every day. But the seed does not grow. Three months later, the other children take beautiful flowers to the king. The boy takes an empty pot. The king says the boy is the winner. People are surprised. The king explains that the seeds are boiled, so no flowers can grow from them. The honest boy wins.",
        "statements": [("The king gives the children flower seeds.", True), ("The boy waters his seed every day.", True), ("The boy takes a beautiful flower to the king.", False), ("The seeds are boiled.", True), ("The boy loses because his pot is empty.", False)],
        "repeat": ["The king gives every child a flower seed.", "The boy waters it every day.", "The seed does not grow.", "The boy's pot is empty.", "The seeds are boiled.", "The honest boy wins."],
        "qa": [
            ("What does the king give every child?", "He gives every child a flower seed.", "他给每个孩子一粒花种。"),
            ("How often does the boy water the seed?", "He waters it every day.", "他每天给它浇水。"),
            ("Does the boy's seed grow?", "No, it does not grow.", "不，它没有发芽。"),
            ("What does the boy take to the king?", "He takes an empty pot.", "他带去一个空花盆。"),
            ("Why can no flowers grow from the seeds?", "The seeds are boiled.", "这些种子是煮过的。"),
            ("Who wins in the end?", "The honest boy wins.", "诚实的男孩获胜了。"),
        ],
    },
    50: {
        "words": [("on time", "on time|right arm|three seeds", 0), ("say sorry", "tell a lie|say sorry|grow flowers", 1), ("keep your word", "keep a pot|give a seed|keep your word", 2), ("be honest", "be honest|be healthy|be hungry", 0), ("tell the truth", "take a photo|tell the truth|have breakfast", 1)],
        "sentences": [
            ("I should give things back on time.", "I should give things back on time.", True),
            ("I should hide a broken doll.", "I should say sorry about a broken doll.", False),
            ("We should keep our word.", "We should keep our word.", True),
            ("The honest boy wins with an empty pot.", "The honest boy wins with an empty pot.", True),
            ("Xiaopu should tell Xiaojiang tomorrow.", "Xiaopu should tell Xiaojiang right now.", False),
        ],
        "responses": [
            ("You break your friend's doll. What should you say?", "I am sorry.|I never saw the doll.|It is breakfast time.", 0),
            ("You borrow a book. What should you do?", "Keep it forever.|Give it back on time.|Hide it in a pot.", 1),
            ("Which sentence uses should correctly?", "He should tells the truth.|He should telling the truth.|He should tell the truth.", 2),
            ("What lesson does the empty pot story teach?", "We should be honest.|We should always have flowers.|We should hide empty pots.", 0),
            ("What does it mean to keep your word?", "Always tell lies.|Do what you promise to do.|Keep every book you borrow.", 1),
        ],
        "dialogues": [
            (["I said I would give your book back today. Here it is.", "Thank you for keeping your word."], "What does the first speaker do?", "Gives the book back on time.|Hides the book.|Breaks the book.", 0),
            (["I broke the doll. I am sorry.", "Thank you for telling me the truth."], "Why does the second speaker say thank you?", "For making breakfast.|For telling the truth.|For growing a flower.", 1),
            (["The boy has an empty pot.", "The king says he is the winner because he is honest."], "What makes the boy the winner?", "A beautiful flower.|A large pot.|Being honest.", 2),
            (["Should I tell my friend about the broken doll?", "Yes, and you should say sorry."], "What should the first speaker do?", "Tell the friend and say sorry.|Hide the doll.|Wait for three months.", 0),
            (["What are your tips for being honest?", "Keep your word and give things back on time."], "Which two tips does the second speaker give?", "Grow flowers and water seeds.|Keep your word and return things on time.|Eat bread and drink milk.", 1),
        ],
        "passage": "Our class makes tips for being honest. We should tell the truth and keep our word. We should give things back on time. If we break something, we should say sorry. In the doll dialogue, Xiaopu should tell Xiaojiang right now. In the empty pot story, the boy takes an empty pot to the king. The boy wins because he is honest. We can learn about honesty from both stories.",
        "statements": [("The class makes tips for being honest.", True), ("The tips say we should keep things we borrow forever.", False), ("We should say sorry if we break something.", True), ("Xiaopu should tell Xiaojiang right now.", True), ("The boy wins because he has the biggest flower.", False)],
        "repeat": ["I should give things back on time.", "I should say sorry.", "We should keep our word.", "We should tell the truth.", "I should be an honest child.", "The honest boy wins."],
        "qa": [
            ("What should you do with things you borrow?", "I should give things back on time.", "我应该按时归还物品。"),
            ("What should you do if you break something?", "I should say sorry.", "我应该道歉。"),
            ("What should we keep?", "We should keep our word.", "我们应该信守承诺。"),
            ("What should we tell?", "We should tell the truth.", "我们应该说实话。"),
            ("What kind of child should you be?", "I should be an honest child.", "我应该做一个诚实的孩子。"),
            ("Why does the boy with the empty pot win?", "He wins because he is honest.", "他因为诚实而获胜。"),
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
        "words": [word(text, opts.split("|"), answer, tag("诚信词汇辨别", i == 0))
                  for i, (text, opts, answer) in enumerate(data["words"])],
        "sentences": [sentence(display, heard, "same" if same else "different", tag("信息对应"))
                      for display, heard, same in data["sentences"]],
        "responses": [response(prompt, opts.split("|"), answer, tag("句型与问答对应", i == 0))
                      for i, (prompt, opts, answer) in enumerate(data["responses"])],
        "dialogues": [dialogue([["f" if i % 2 == 0 else "m", text] for i, text in enumerate(clips)],
                               question, opts.split("|"), answer, tag("诚信情境与细节"))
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
                  week=10, day=day-45, scope=f"4A Unit 8 {pages}", difficulty=difficulty)
    count = sum(len(section["questions"]) for section in sections)
    listening = dict(common, course_id=cid, title=f"四上·第{day}课｜Unit 8{title}（听力）",
                     course_type="weekly_test" if day == 50 else "training", est_minutes=lmins,
                     scoring={"per_question": 100//count, "total": 100},
                     test_audio=f"static/audio/listening/{cid}/hello.mp3",
                     test_transcript=[["n", "Hello! Can you hear me? Let us begin."]], sections=sections)
    qs = [dict(type="repeat", text=text, tag=tag("教材句型跟读")) for text in data["repeat"]]
    qs += [dict(type="qa", question=q, expected=expected, hint=f"用完整句回答：{hint}",
                tag=tag("引导问答与信息对应", i == 0))
           for i, (q, expected, hint) in enumerate(data["qa"])]
    for i, q in enumerate(qs, 1):
        q.update(id=i, audio=f"static/audio/speaking/S{pair}/q{i:02d}.mp3", parent_note=parent_note(q["tag"]))
    speaking = dict(common, course_id="S"+pair, title=f"四上·第{day}课｜Unit 8{title}（口语）",
                    course_type="weekly_review" if day == 50 else "training", est_minutes=smins, questions=qs)
    return listening, speaking


def documents(pairs):
    mapping = ["# Unit 8 D46–D50 教材与课程映射", "",
               "2026-12-07。使用确认版B010 p63–70。五组听力和口语同范围，按D34开放。",
               "", "| 课次 | 教材 | 听力／口语题数 | 内容 |", "|---|---|---:|---|"]
    parent = ["# Unit 8 D46–D50 家长版答案与原文", "", "听力原文为依据确认版教材编写的练习。", ""]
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
    mapping += ["", "p63–65 诚信词汇与朋友。p66–67 娃娃对话及 should + 动词原形。p68–69 空花盆故事。p70 诚信提示及单元综合。",
                "", "p64 无原音轨的连线题另编信息完整的练习。娃娃弄坏的是左臂，妈妈建议现在告知。空花盆故事只使用课文给出的三个月、每天浇水、煮过的种子及诚实男孩获胜，不增补男孩姓名或继承王位情节。歌谣语句按朗读处理，其余新情境在各题内明确给出。",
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
