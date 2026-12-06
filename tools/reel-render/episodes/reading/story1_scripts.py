"""讀完之後 故事集第一批（2026-12-06 起）：書裡一個真實人物或事件的故事。
規則（Jim 12/06）：第一句講反差或沒人知道的事；前 3 秒講到最衝擊那句；30–45 秒；
書名只在片尾「這個故事出自《＿》」；真實照片／地圖／示意動畫；不捏造數字人名。
每句的事實都對過 Jim 電子書庫裡那本書的原文（見 note）。
執行：python3 story1_scripts.py → 寫出 reading_s01.json … reading_s10.json（圖片 key 由 IMAGES 補）。
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
BASE = {"brand": "讀完之後", "accent": ["#ffffff", "#9aa4b2"], "tts": {"engine": "elevenlabs"},
        "look": {"key": 50, "bpm": 86, "mode": "minor"}}


def L(zh, en, v, hl=None, say=None):
    d = {"zh": zh, "en": en, "hl": hl or [], "v": v}
    if say:
        d["say"] = say
    return d


EP = {}

EP["s01"] = dict(tag="真實故事｜1661", book="權力的48條法則", lines=[
    L("他辦了一場讓所有人驚呆的派對，第二天就被逮捕了。", "He threw a party that stunned everyone. The next day, he was arrested.",
      ["photo", "vaux", "法國・維孔子爵城堡", "wide"], ["第二天就被逮捕"]),
    L("1661 年，他是法王路易十四的財政大臣，富凱。", "1661. Nicolas Fouquet, finance minister to Louis XIV.",
      ["year", "1661", "路易十四的財政大臣"], ["富凱"], "一六六一年，他是法王路易十四的財政大臣，富凱。"),
    L("為了討國王歡心，他在剛落成的城堡辦了一場前所未有的盛宴。", "To win the king's favour, he threw an unprecedented feast at his new château.",
      ["photo", "fouquet", "尼古拉・富凱", "tall"], ["前所未有"]),
    L("七道主菜、煙火，莫里哀還親自登台演戲。", "Seven main courses, fireworks, and Molière himself on stage.",
      ["num", 7, "", "道主菜", "還有煙火和莫里哀的戲"], ["莫里哀"]),
    L("賓客都說，這是他們見過最驚人的宴會。", "Guests called it the most astonishing party they had ever seen.",
      ["photo", "versailles", "宴會的花園，後來成了凡爾賽宮的靈感", "wide"], ["最驚人"]),
    L("隔天，國王的衛隊長達達尼昂把他抓了。", "The next day, the king's captain d'Artagnan arrested him.",
      ["photo", "louis", "路易十四", "tall"], ["達達尼昂"]),
    L("他被判盜竊國家財富，在山上的單人牢房度過人生最後 20 年。", "Convicted of stealing state funds, he spent his last 20 years in a mountain cell.",
      ["num", 20, "", "年", "單人牢房"], ["最後 20 年"], "他被判盜竊國家財富，在山上的單人牢房度過人生最後二十年。"),
    L("國王的心裡話是：誰都不能比我更耀眼。", "The king's real message: no one outshines me.",
      ["word", "不能比我更耀眼", "Never outshine the master"], ["更耀眼"]),
    L("這個故事出自《權力的48條法則》。如果是你，會把功勞讓給老闆嗎？", "From The 48 Laws of Power. Would you let your boss take the credit?",
      ["chips", ["會", "不會"], "留言告訴我"], ["權力的48條法則"], "這個故事出自《權力的四十八條法則》。如果是你，會把功勞讓給老闆嗎？"),
])

EP["s02"] = dict(tag="真實故事｜1720", book="世界金融史", money=True, lines=[
    L("發現萬有引力的牛頓，在股市賠了兩萬英鎊。", "Isaac Newton, who discovered gravity, lost £20,000 in the stock market.",
      ["photo", "newton", "艾薩克・牛頓", "tall"], ["兩萬英鎊"]),
    L("1720 年，英國南海公司的股票瘋狂上漲。", "1720. South Sea Company shares were soaring like crazy.",
      ["year", "1720", "南海泡沫"], ["瘋狂上漲"], "一七二零年，英國南海公司的股票瘋狂上漲。"),
    L("那時的牛頓不是象牙塔裡的教授，他已經在皇家造幣局工作二十幾年。", "Newton was no ivory-tower professor by then; he had run the Royal Mint for over 20 years.",
      ["photo", "tower", "倫敦塔，當年的皇家造幣局所在", "wide"], ["造幣局"]),
    L("連他都進場了，泡沫一破，賠掉兩萬英鎊。", "Even he bought in. When the bubble burst, he lost £20,000.",
      ["num", 20000, "£", "", "牛頓在南海泡沫的損失"], ["兩萬英鎊"], "連他都進場了，泡沫一破，賠掉兩萬英鎊。"),
    L("書裡寫，他感嘆：我算得出天體的運行，卻算不出人類的瘋狂。", "He sighed: I can calculate the motions of the heavens, but not the madness of people.",
      ["word", "人類的瘋狂", "the madness of people"], ["人類的瘋狂"]),
    L("作者說，這場泡沫其實是一場精心策劃的詐騙。", "The author calls the bubble a carefully planned fraud.",
      ["photo", "southsea", "諷刺南海泡沫的版畫", "wide"], ["精心策劃的詐騙"]),
    L("最聰明的人，也會在大家都在賺的時候失去判斷。", "Even the smartest lose judgement when everyone else is making money.",
      ["cmp", "天才物理學家", "賠兩萬英鎊", "聰明擋不住從眾"], ["失去判斷"]),
    L("這個故事出自《世界金融史》。泡沫最高點，你會收手嗎？", "From A History of World Finance. Would you sell at the peak?",
      ["chips", ["會收手", "再等等"], "留言告訴我"], ["世界金融史"]),
])

EP["s03"] = dict(tag="真實故事｜1915", book="當我們不再理解世界", lines=[
    L("他讓幾千萬人免於餓死，也親手發動了毒氣戰。", "He saved tens of millions from starvation, and he launched gas warfare himself.",
      ["photo", "haber", "德國化學家 哈伯", "tall"], ["毒氣戰"]),
    L("哈伯是第一個從空氣中提煉出氮的人，那是植物最需要的養分。", "Fritz Haber was the first to pull nitrogen out of the air, the nutrient plants need most.",
      ["photo", "wheat", "氮肥讓糧食產量大增", "wide"], ["從空氣中提煉出氮"]),
    L("書裡說，要不是他，數以千萬計的人可能死於糧食短缺。", "Without him, the book says, tens of millions might have died of hunger.",
      ["word", "數以千萬計", "tens of millions"], ["數以千萬計"]),
    L("1915 年，他親自策劃了伊珀爾的毒氣攻擊。", "In 1915, he personally planned the gas attack at Ypres.",
      ["photo", "ypresmap", "1915・比利時伊珀爾戰線", "sq"], ["伊珀爾"], "一九一五年，他親自策劃了伊珀爾的毒氣攻擊。"),
    L("那一仗，一千五百名士兵死在戰場上。", "1,500 soldiers died on that battlefield.",
      ["num", 1500, "", "名士兵", "伊珀爾毒氣攻擊"], ["一千五百名"]),
    L("他的妻子克拉拉，德國第一位女化學博士，指控他把科學變成殺人的武器。", "His wife Clara, Germany's first woman PhD in chemistry, accused him of turning science into a weapon.",
      ["photo", "clara", "克拉拉・伊梅瓦爾", "tall"], ["克拉拉"]),
    L("那一夜，克拉拉死了。隔天，哈伯照樣回到前線。", "That night, Clara died. The next day, Haber went back to the front.",
      ["cmp", "救了千萬人", "毒氣之父", "同一個人"], ["回到前線"]),
    L("這個故事出自《當我們不再理解世界》。你會怎麼評價他？", "From When We Cease to Understand the World. How would you judge him?",
      ["chips", ["英雄", "罪人"], "留言告訴我"], ["當我們不再理解世界"]),
])

EP["s04"] = dict(tag="真實故事｜1971", book="路西法效應", lines=[
    L("原本要做兩週的實驗，第六天就被迫喊停。", "An experiment planned for two weeks was stopped after six days.",
      ["cmp", "預計 14 天", "第 6 天喊停", "史丹佛監獄實驗"], ["第六天"]),
    L("1971 年，史丹佛大學的地下室，被改造成一座假監獄。", "1971. A basement at Stanford University was turned into a fake prison.",
      ["photo", "jordan", "史丹佛大學 喬丹樓", "wide"], ["假監獄"], "一九七一年，史丹佛大學的地下室，被改造成一座假監獄。"),
    L("一群大學生看報紙廣告來報名，一天領 15 美元。", "College students answered a newspaper ad, paid 15 dollars a day.",
      ["num", 15, "$", "", "一天的酬勞"], ["15 美元"], "一群大學生看報紙廣告來報名，一天領十五美元。"),
    L("他們被隨機分成獄卒和囚犯。", "They were randomly split into guards and prisoners.",
      ["cmp", "獄卒", "囚犯", "隨機分配"], ["隨機"]),
    L("幾天之內，獄卒的行為出現超乎想像的改變。", "Within days, the guards changed beyond imagination.",
      ["photo", "cell", "示意", "wide"], ["超乎想像"]),
    L("好幾名囚犯情緒崩潰，實驗只能提早結束。", "Several prisoners broke down, and the study had to end early.",
      ["word", "情緒崩潰", "breakdown"], ["崩潰"]),
    L("主持實驗的心理學家金巴多，後來花了三十多年寫下這件事。", "Psychologist Philip Zimbardo, who ran it, later wrote the full story.",
      ["photo", "zimbardo", "心理學家 金巴多", "tall"], ["金巴多"]),
    L("這個故事出自《路西法效應》。換你當獄卒，會不一樣嗎？", "From The Lucifer Effect. If you were a guard, would you be different?",
      ["chips", ["會", "不會"], "留言告訴我"], ["路西法效應"]),
])

EP["s05"] = dict(tag="真實故事｜1961", book="決勝籌碼", money=True, lines=[
    L("兩個數學家，帶著一台藏在身上的電腦去玩輪盤。", "Two mathematicians took a hidden computer to the roulette table.",
      ["photo", "roulette", "輪盤", "wide"], ["藏在身上的電腦"]),
    L("一個是資訊理論之父夏農，一個是年輕的索普。", "One was Claude Shannon, father of information theory. The other, young Ed Thorp.",
      ["photo", "shannon", "克勞德・夏農", "tall"], ["夏農", "索普"]),
    L("他們花一千五百美元買了一台真正的輪盤，在家裡做實驗。", "They spent $1,500 on a real roulette wheel and experimented at home.",
      ["num", 1500, "$", "", "從雷諾市訂來的輪盤"], ["一千五百美元"]),
    L("做出一台菸盒大小、12 個電晶體的裝置。", "They built a cigarette-pack-sized device with 12 transistors.",
      ["num", 12, "", "個電晶體", "菸盒大小，放口袋"], ["12 個電晶體"], "做出一台菸盒大小、十二個電晶體的裝置。"),
    L("用大拇趾踩鞋子裡的開關計時，耳機裡的 Do Re Mi 告訴你押哪一區。", "A toe switch in the shoe kept time; Do-Re-Mi in an earpiece told you where to bet.",
      ["word", "Do Re Mi", "a tone for each zone"], ["Do Re Mi"], "用大拇趾踩鞋子裡的開關計時，耳機裡的多雷米，告訴你押哪一區。"),
    L("後來索普寫了一本書，教大家怎麼打敗莊家。", "Thorp later wrote a book on how to beat the dealer.",
      ["photo", "blackjack", "二十一點牌桌", "wide"], ["打敗莊家"]),
    L("同一套數學，他接著帶去了華爾街。", "Then he took the same math to Wall Street.",
      ["cmp", "賭場", "華爾街", "同一套數學"], ["華爾街"]),
    L("這個故事出自《決勝籌碼》。換你有這套數學，會去賭場還是股市？", "From Fortune's Formula. With that math, casino or stock market?",
      ["chips", ["賭場", "股市"], "留言告訴我"], ["決勝籌碼"]),
])

EP["s06"] = dict(tag="真實故事｜1985", book="晶片戰爭", lines=[
    L("他沒當上德州儀器的執行長，54 歲才被台灣找回來。", "Passed over as CEO of Texas Instruments, he was called to Taiwan at 54.",
      ["photo", "chang", "張忠謀", "tall"], ["54 歲"], "他沒當上德州儀器的執行長，五十四歲才被台灣找回來。"),
    L("張忠謀在德儀做了 20 多年，被排除在接班人選之外。", "Morris Chang spent over 20 years at TI, then was left out of the succession.",
      ["photo", "ti", "德州儀器", "wide"], ["接班人選之外"], "張忠謀在德儀做了二十多年，被排除在接班人選之外。"),
    L("1985 年，台灣政府打電話給他：告訴我，你需要多少錢。", "1985. Taiwan's government called: Tell me how much money you need.",
      ["year", "1985", "一張空白支票"], ["需要多少錢"], "一九八五年，台灣政府打電話給他：告訴我，你需要多少錢。"),
    L("他後來說，台灣對他來說，是個陌生的地方。", "He later said Taiwan was a strange place to him.",
      ["photo", "taiwan", "新竹", "wide"], ["陌生的地方"]),
    L("他帶回一個在德儀被擱下的點子：只幫別人生產晶片，自己不設計。", "He brought back an idea TI never used: make other people's chips, design none of your own.",
      ["cmp", "自己設計", "只幫客戶生產", "晶圓代工"], ["自己不設計"]),
    L("台積電不跟客戶競爭，客戶成功，它就成功。", "TSMC never competes with its customers. When they win, it wins.",
      ["photo", "wafer", "晶圓", "sq"], ["客戶成功"]),
    L("這個點子，讓全世界的晶片設計公司都有了工廠。", "That idea gave every chip designer in the world a factory.",
      ["word", "晶圓代工", "the foundry model"], ["晶圓代工"]),
    L("這個故事出自《晶片戰爭》。54 歲，你還敢重新開始嗎？", "From Chip War. At 54, would you dare to start over?",
      ["chips", ["敢", "不敢"], "留言告訴我"], ["晶片戰爭"], "這個故事出自《晶片戰爭》。五十四歲，你還敢重新開始嗎？"),
])

EP["s07"] = dict(tag="真實故事｜2008", book="馬斯克傳", lines=[
    L("火箭連炸三次，錢只夠發射三次。", "Three rockets failed. He only had money for three.",
      ["num", 3, "", "次失敗", "獵鷹一號"], ["錢只夠發射三次"]),
    L("2008 年，SpaceX 的獵鷹一號連續三次發射失敗。", "2008. SpaceX's Falcon 1 failed three launches in a row.",
      ["photo", "falcon1", "獵鷹一號從瓜加林環礁升空（2009 年）", "wide"], ["三次發射失敗"], "二零零八年，SpaceX 的獵鷹一號連續三次發射失敗。"),
    L("特斯拉也在燒錢，馬斯克本人接近破產。", "Tesla was burning cash too. Musk himself was close to broke.",
      ["word", "接近破產", "nearly broke"], ["接近破產"]),
    L("救他的，是八年前把他趕下 PayPal 執行長的那群人。", "His rescuers were the people who ousted him as PayPal's CEO eight years earlier.",
      ["cmp", "八年前趕他下台", "現在出錢救他", "PayPal 黑手黨"], ["趕下"]),
    L("提爾的創辦人基金，投資了兩千萬美元。", "Peter Thiel's Founders Fund invested 20 million dollars.",
      ["num", 2000, "$", "萬", "創辦人基金的投資"], ["兩千萬美元"]),
    L("那年 9 月，第四次發射，獵鷹一號終於進入軌道。", "That September, on the fourth try, Falcon 1 reached orbit.",
      ["photo", "kwaj", "發射地：太平洋上的瓜加林環礁", "sq"], ["第四次"], "那年九月，第四次發射，獵鷹一號終於進入軌道。"),
    L("他說：這就是業力，很有趣。", "He said: That's karma. It's interesting.",
      ["word", "這就是業力", "That's karma"], ["業力"]),
    L("這個故事出自《馬斯克傳》。如果是你，會投資當年被你趕走的人嗎？", "From Elon Musk by Walter Isaacson. Would you back someone you once pushed out?",
      ["chips", ["會", "不會"], "留言告訴我"], ["馬斯克傳"]),
])

EP["s08"] = dict(tag="真實故事｜1982", book="原則", money=True, lines=[
    L("後來管理全世界最大避險基金的人，曾經跟爸爸借 4,000 美元撐日子。", "The man who'd run the world's biggest hedge fund once borrowed $4,000 from his dad to get by.",
      ["num", 4000, "$", "", "向父親借的錢"], ["4,000 美元"], "後來管理全世界最大避險基金的人，曾經跟爸爸借四千美元撐日子。"),
    L("1982 年，達利歐在國會和電視上，篤定地說美國要陷入蕭條。", "In 1982, Ray Dalio told Congress and TV that a depression was coming.",
      ["photo", "dalio", "瑞・達利歐", "tall"], ["蕭條"], "一九八二年，達利歐在國會和電視上，篤定地說美國要陷入蕭條。"),
    L("結果股市開始一輪大牛市，他全錯了。", "Instead, a huge bull market began. He was completely wrong.",
      ["cmp", "預言蕭條", "大牛市", "1982 年"], ["全錯了"]),
    L("付不出薪水，同事一個個離開，公司只剩他自己。", "He couldn't pay salaries. One by one they left, until only he remained.",
      ["word", "只剩他自己", "a one-man firm"], ["只剩他自己"]),
    L("他賣掉第二輛車，說自己是個自以為是的笨蛋。", "He sold his second car and called himself an arrogant jerk.",
      ["photo", "nyse", "紐約證交所", "wide"], ["自以為是"]),
    L("從此他把「我知道我是對的」，改成「我怎麼知道我是對的」。", "From then on, 'I know I'm right' became 'How do I know I'm right?'",
      ["cmp", "我知道我是對的", "我怎麼知道", "思維的轉彎"], ["我怎麼知道我是對的"]),
    L("他開始去找跟他看法不同、最聰明的人。", "He went looking for the smartest people who disagreed with him.",
      ["word", "找不同意你的人", "seek disagreement"], ["看法不同"]),
    L("這個故事出自《原則》。被證明錯了，你會先找藉口，還是找原因？", "From Principles. When you're proven wrong, excuses or causes?",
      ["chips", ["藉口", "原因"], "留言告訴我"], ["原則"]),
])

EP["s09"] = dict(tag="真實故事｜2023", book="奧爾特曼傳", lines=[
    L("他被自己創辦的公司開除，不到一週又回來當執行長。", "Fired from the company he co-founded, he was back as CEO within a week.",
      ["photo", "altman", "山姆・奧爾特曼", "tall"], ["不到一週"]),
    L("2023 年 11 月 17 日，OpenAI 董事會突然解雇奧爾特曼。", "On November 17, 2023, OpenAI's board suddenly fired Sam Altman.",
      ["year", "11/17", "2023 年"], ["突然解雇"], "二零二三年十一月十七日，OpenAI 董事會突然解雇奧爾特曼。"),
    L("微軟馬上宣布，要讓他帶團隊進微軟。", "Microsoft immediately said he'd lead a team inside Microsoft.",
      ["photo", "nadella", "微軟執行長 納德拉", "tall"], ["微軟"]),
    L("770 名員工裡，有 700 人簽了公開信。", "Of 770 employees, 700 signed an open letter.",
      ["num", 700, "", "人簽名", "全公司 770 人"], ["700 人"], "七百七十名員工裡，有七百人簽了公開信。"),
    L("信裡說：董事會不辭職，我們就跟他走。", "The letter said: if the board stays, we leave with him.",
      ["word", "不辭職就走", "resign or we leave"], ["我們就跟他走"]),
    L("連參與開除他的蘇茨克弗，也簽了名。", "Even Ilya Sutskever, who helped oust him, signed.",
      ["photo", "sutskever", "蘇茨克弗（左）與奧爾特曼", "wide"], ["也簽了名"]),
    L("11 月 21 日，OpenAI 宣布：奧爾特曼回來了。", "On November 21, OpenAI announced Altman was back.",
      ["cmp", "11/17 被開除", "11/21 回來", "四天"], ["回來了"], "十一月二十一日，OpenAI 宣布：奧爾特曼回來了。"),
    L("這個故事出自《奧爾特曼傳》。換你是員工，你站哪一邊？", "From the biography of Sam Altman. If you worked there, whose side?",
      ["chips", ["員工連署", "董事會"], "留言告訴我"], ["奧爾特曼傳"]),
])

EP["s10"] = dict(tag="真實故事｜1942", book="Prisoners of Our Thoughts", lines=[
    L("他在集中營裡，用偷來的紙片，重寫一本被沒收的書。", "In a concentration camp, on stolen scraps of paper, he rewrote a confiscated book.",
      ["photo", "frankl", "維克多・弗蘭克", "tall"], ["偷來的紙片"]),
    L("1942 年 9 月，維也納的精神科醫師弗蘭克，和家人一起被抓走。", "September 1942. Viennese psychiatrist Viktor Frankl was deported with his family.",
      ["year", "1942", "被送進集中營"], ["弗蘭克"], "一九四二年九月，維也納的精神科醫師弗蘭克，和家人一起被抓走。"),
    L("接下來三年，他失去了妻子、父母和兄弟。", "Over the next three years he lost his wife, his parents and his brother.",
      ["word", "三年", "three dark years"], ["失去了"]),
    L("他的第一本書手稿，被納粹沒收了。", "The Nazis confiscated the manuscript of his first book.",
      ["photo", "theresienstadt", "特雷津集中營", "wide"], ["沒收"]),
    L("在最後一個營區，他得了傷寒，差點死去。", "In the last camp, he nearly died of typhoid.",
      ["photo", "camps", "他待過的四個營區", "wide"], ["傷寒"]),
    L("他靠著在偷來的紙片上，一句一句把手稿寫回來，撐了下去。", "He kept going by rebuilding the manuscript, line by line, on stolen paper.",
      ["cmp", "被沒收", "重寫回來", "一句一句"], ["撐了下去"]),
    L("他說：我能活下來，原因之一是我決心要把那份手稿寫回來。", "He said: I owe my survival partly to my resolve to rebuild that manuscript.",
      ["word", "決心寫回來", "my resolve"], ["決心"]),
    L("這個故事出自《Prisoners of Our Thoughts》。撐不下去的時候，是什麼讓你繼續？", "From Prisoners of Our Thoughts. When you can't go on, what keeps you going?",
      ["q", "？", "留言告訴我"], ["Prisoners of Our Thoughts"], "這個故事出自《思想的囚徒》這本書。撐不下去的時候，是什麼讓你繼續？"),
])

# 圖片：key → {src, credit, page}，挑完 Commons 候選後補
IMAGES = json.loads((HERE / "story1_images.json").read_text(encoding="utf-8"))

if __name__ == "__main__":
    for k, e in EP.items():
        n = sum(len(l.get("say", l["zh"])) for l in e["lines"])
        ep = dict(id=f"reading_{k}", tag=e["tag"], **BASE, images={}, lines=e["lines"])
        for l in e["lines"]:
            if l["v"][0] == "photo":
                key = l["v"][1]
                ep["images"][key] = IMAGES.get(f"{k}_{key}", {"src": "MISSING"})
        (HERE / f"reading_{k}.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1), encoding="utf-8")
        miss = [x for x, v in ep["images"].items() if v.get("src") == "MISSING"]
        print(k, e["book"], f"{n} 字（約 {n/4.6:.0f} 秒）", "缺圖:", miss)
