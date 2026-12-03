import re, json, sys

src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()

secs = re.findall(r'<section.*?</section>', s, re.S)
assert len(secs) == 44, len(secs)
m = re.search(r'const notes=(\[.*?\]);', s, re.S)
notes = json.loads(m.group(1))
assert len(notes) == 44

def title_of(sec):
    return re.search(r'<h2>(.*?)</h2>', sec).group(1)

def make(kind, title, body, eyebrow=''):
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ''
    return (f'<section class="slide {kind}" aria-label="X"><div class="slide-inner">{eb}'
            f'<h2>{title}</h2><div class="deco-line"></div>{body}</div></section>')

def points(items):
    return '<ul class="points">' + ''.join(
        f'<li><span class="num">{i}</span><span>{t}</span></li>' for i, t in enumerate(items, 1)) + '</ul>'

def compare(left, right):
    def col(c, cls):
        rows = ''.join(f'<li><b>{k}</b>{v}</li>' for k, v in c['rows'])
        return (f'<article class="{cls}"><h3>{c["title"]}</h3><p class="cmp-sub">{c["sub"]}</p>'
                f'<ul>{rows}</ul><p class="cmp-foot">{c["foot"]}</p></article>')
    return f'<div class="compare">{col(left, "cmp-a")}{col(right, "cmp-b")}</div>'

def flow(steps):
    return '<div class="flow">' + '<i>→</i>'.join(f'<span>{x}</span>' for x in steps) + '</div>'

S = {i + 1: secs[i] for i in range(44)}   # original slides, 1-based
N = {i + 1: notes[i] for i in range(44)}

# ---------- new slides from PDF pages ----------
journey = make('content', '今天的旅程：從資料走到教案',
    '<div class="journey">'
    '<article><span class="card-num">01</span><h3>工具啟航</h3><p>認識需求與工具操作</p></article>'
    '<article><span class="card-num">02</span><h3>自由探索</h3><p>學自己想學的主題</p></article>'
    '<article><span class="card-num">03</span><h3>核心萃取</h3><p>教材分析與簡單出題</p></article>'
    '<article><span class="card-num">04</span><h3>教案煉成</h3><p>教案與一項媒材</p></article>'
    '<article><span class="card-num">05</span><h3>視覺說課</h3><p>說課簡報與回饋</p></article>'
    '<article><span class="card-num">06</span><h3>行動學習</h3><p>手機／iPad 實作與收斂</p></article>'
    '</div><div class="takeaway">中間有一次休息。</div>')

why_nb = make('content', '為什麼需要 Notebook？直接用 Gemini 不就好了？', compare(
    {'title': 'Gemini', 'sub': '通用型 AI 助理',
     'rows': [('適合任務', '發想、改寫、搜尋、腦力激盪'), ('主要依據', '網路資料與過往對話'), ('優勢', '彈性高，適合找靈感')],
     'foot': '想換個說法、找靈感：先用 Gemini'},
    {'title': 'Gemini Notebook', 'sub': '專屬備課工作區',
     'rows': [('適合任務', '教材分析、來源整理、教案與評量設計'), ('主要依據', '你親自選定的來源（教材）'), ('優勢', '有來源引用，容易追查')],
     'foot': '想根據課本與課綱備課：用 Notebook'}))

plan = make('content', '我需要課金嗎？方案選擇指南', compare(
    {'title': '免費／Standard', 'sub': '先試用一個單元',
     'rows': [('筆記本數量', '每人最多 100 本'), ('來源', '每本最多 50 個（筆記除外）'), ('對話', '標準 AI 用量'), ('語音摘要', '依帳號剩餘用量')],
     'foot': '適合：偶爾備課、先試用一個單元'},
    {'title': '付費／AI Pro', 'sub': '大量備課',
     'rows': [('筆記本數量', '每人最多 500 本'), ('來源', '每本最多 300 個（筆記除外）'), ('對話', '標準的 4 倍 AI 用量'), ('語音摘要', '依帳號剩餘用量')],
     'foot': '適合：跨年級備課、頻繁產出教材'}) +
    '<div class="takeaway">凱琳老師建議：先用免費版完成一個單元，再依使用頻率判斷是否升級。<br>'
    '<span class="small">AI 用量依運算量計算，非固定每日次數；以帳號顯示為準。<br>'
    '查核：2026-12-03｜<a href="https://support.google.com/gemininotebook/answer/16213268?hl=zh-Hant" target="_blank" rel="noopener noreferrer">官方方案</a>・'
    '<a href="https://support.google.com/gemininotebook/answer/17670842?hl=zh-Hant" target="_blank" rel="noopener noreferrer">AI 用量說明</a></span></div>')

feed = make('content', '餵給 AI 的養分：核心教材 vs. 來源補充', compare(
    {'title': '第一層：核心教材', 'sub': '我真正要教什麼？',
     'rows': [('', '任教版本課本'), ('', '該領域課程綱要'), ('', '教師手冊'), ('', '素養導向命題策略')],
     'foot': '核心教材自己放進來，不要交給 AI 猜！'},
    {'title': '第二層：來源補充', 'sub': '有哪些資料可以幫我教得更好？',
     'rows': [('搜尋', '用 Fast Research 找資料'), ('判斷', '作者、日期、出處可不可信？'), ('加入', '挑選後才加入筆記本')],
     'foot': '不是搜尋完就全部加入，需經教師判斷。'}))

branches = make('content', '從教案長出枝葉',
    '<div class="cards">'
    '<article><span class="card-num">給學生</span><h3>一項學習媒材</h3><p>學習單、概念整理或複習題；註明適用對象、學生指令，附教師參考答案與來源。</p></article>'
    '<article><span class="card-num">給老師</span><h3>六頁說課簡報</h3><p>教學情境、學習目標、教材重點與困難、活動流程、評量證據、差異化與反思。</p></article>'
    '</div><div class="takeaway">只要教案地基打得穩，媒材與簡報就能精準生成。</div>')

# ---------- edits to existing slides ----------
def edit(n, old, new, count=1):
    assert old in S[n], (n, old)
    S[n] = S[n].replace(old, new, count)

# cover: remove workshop length
edit(1, '許凱琳老師｜180 分鐘實作工作坊', '許凱琳老師｜實作工作坊')
# outcomes (4 and 42)
for n in (4, 42):
    edit(n, '<span>說課：簡報</span>', '<span>說課：用簡報分享自己的教案。</span>')
    edit(n, '<span>得到一些生活應用的想活。</span>', '<span>生活應用：找到下一次使用的時刻。</span>')
edit(4, '<h2>今天的學習與實作</h2>', '<h2>今天的三個成果</h2>')
S[4] = S[4].replace('<li><span class="num">4</span>', '<li><span class="num">4</span>')
# 課前準備 4+5 merged
edit(8, '<li><span class="num">4</span><span>下載講師雲端硬碟準備的課程包</span></li><li><span class="num">5</span><span>任教領域課程綱要、 素養導向命題策略、各類教學策略資料、 各類試卷（出版社）</span></li>',
     '<li><span class="num">4</span><span>下載講師準備的課程包：任教領域課程綱要、素養導向命題策略、教學策略資料、各版本試卷。</span></li>')
edit(8, '開啟本次 Padlet 以及操作筆記', '開啟本次 Padlet 與操作筆記。')
# three pillars: add English names from PDF
edit(11, '<h3>來源</h3>', '<h3>來源 Sources</h3>')
edit(11, '<h3>對話</h3>', '<h3>對話 Chat</h3>')
edit(11, '<h3>工作室</h3>', '<h3>工作室 Studio</h3>')
edit(11, '<h2>來源、對話、工作室</h2>', '<h2>備課工作區的三大核心支柱</h2>')
# 自主學習: remove "30 分鐘"
edit(14, '這 30 分鐘，學你自己想學的。', '先學你自己想學的。')
edit(14, '<h2>自由主題自主學習</h2>', '<h2>暖身：自由主題自主學習</h2>')
edit(16, '<span>我的來源與可信程度〔請填寫〕</span>', '<span>記下每份來源的作者、日期與可信程度。</span>')
# Life-topic exploration: approachable questions with independent copy buttons.
life_prompts = [
    ('入門認識', '我想學習〔咖啡〕，請根據勾選來源，用初學者聽得懂的方式介紹三個入門重點，各舉一個生活例子。'),
    ('生活應用', '我對〔攝影〕有興趣，請根據勾選來源，告訴我三個今天就能用在生活中的小技巧，並說明怎麼做。'),
    ('動手嘗試', '我想開始〔種植物〕，請根據勾選來源，設計一個新手能完成的小練習，列出準備物品、操作步驟與觀察重點。'),
    ('延伸探索', '我想多了解〔旅行〕，請根據勾選來源，提出三個值得繼續探索的有趣問題，讓我選一個再聊下去。'),
]
S[18] = make('content life-dialogue', '對話與整理', '<p class="small">把〔 〕裡的主題換成你的興趣，選一句開始聊。</p><div class="life-prompts">' + ''.join(f'<div class="prompt"><div class="prompt-top"><span>{label}</span><button class="copy" data-copy="life-prompt-{i}">複製提示詞</button></div><p id="life-prompt-{i}">{text}</p></div>' for i, (label, text) in enumerate(life_prompts)) + '</div>')
N[18] = '以生活興趣開始對話：入門認識、生活應用、動手嘗試、延伸探索。主題可自行替換為咖啡、攝影、旅行、運動、音樂或植物；依已勾選來源提問。'
# Studio exploration with reflection on preferences for this learning task.
S[19] = make('content studio-learning', '用不同形式來學習', '<div class="studio-layout"><div><p class="lead">點選右側工作室，試試不同的學習形式。</p><div class="studio-reflection"><h3>想一想</h3><ul><li>這次學習，你比較想用耳朵聽，還是用眼睛看？</li><li>語音、影片或心智圖，哪一種能幫你理解這個主題？</li><li>換一種形式，你會發現什麼不同？</li></ul></div></div><figure class="studio-screenshot"><img src="images/notebook-studio.png" alt="Notebook 工作室截圖：語音摘要、簡報、影片摘要、心智圖、報告、學習卡、測驗與資訊圖表"></figure></div><div class="takeaway">選擇適合這次學習的形式，回到來源確認內容。</div>')
N[19] = '讓學員依目前主題比較聽、看等不同形式，選一種試用後再換一種；以當次偏好為起點，避免固定分類成聽覺型或視覺型。'
# Slide 18 introduces adding sources before the analysis prompts.
edit(21, '<h2>教材分析與三題小測驗</h2>', '<h2>加入來源：準備備課資料</h2>')
edit(21, '另建「教學備課｜年級領域單元」筆記本，加入教材PDF。', '建立「教學備課｜年級領域單元」筆記本，點選「新增來源」，加入本單元教材 PDF。')
edit(21, '加入講師給予的資料', '加入講師課程包中的課綱、教學策略與指定教案格式。')
edit(21, '確認來源之後，只選取這次單元需要的資料。', '確認來源已處理完成、內容可閱讀，再勾選這次備課需要的資料。')

# 教材分析: five analysis points from PDF p8
edit(22, '</div></div></section>', '</div><div class="takeaway">分析五要素：核心概念・來源位置・學生困難・來源明示・教學推論</div></div></section>')
edit(24, '<h2>休息 10 分鐘</h2>', '<h2>休息一下</h2>')
edit(24, '<div class="actions"><a class="link" href="templates.html">開啟實作範本 ↗</a></div>', '')
# 教案: PDF p10
edit(26, '<div class="deco-line"></div>', '<div class="deco-line"></div><p class="small">請先上傳「素養導向教案格式」到來源區。</p>')
edit(26, '</div></div></section>', '</div>' + flow(['教材分析', '擬定目標', '評量設計', '產出教案草稿']) + '</div></section>')
# 教案查核: PDF p11
edit(27, '<h2>教案查核與修訂</h2>', '<h2>AI 提案，教師決策</h2>')
edit(27, '<div class="deco-line"></div>', '<div class="deco-line"></div><ul class="checks"><li>目標是否可觀察？</li><li>活動是否支持目標？</li><li>評量能否看見學習？</li><li>時間加總是否正確？</li><li>學生困難是否有支持策略？</li></ul>')
edit(28, '<span>教材 → 對話草稿 → 查核修訂 →加入記事→ 教案定稿 → 加入來源。</span>', '<span>確認無誤後，把教案加入記事，再轉成來源。</span>')
edit(28, '</ul>', '<li><span class="num">4</span><span>也可以在來源處直接新增記事，之後可以修改。</span></li></ul>')
# 視覺化 takeaway: PDF p13
edit(33, '</div></div></section>', '</div><div class="takeaway">利用 AI 的風格轉譯能力，讓說課素材更吸睛。</div></div></section>')
# 手機: fix double numbering
for n, pre in ((37, ['1.', '2.', '3.']), (38, ['4.', '5.', '6.'])):
    for p in pre:
        edit(n, '<span>' + p, '<span>')
edit(37, '<span>試聽預先備妥的語音摘要，示範如何記下追問。</span>', '<span>試聽語音摘要，利用通勤時間記下追問。</span>')
# 文字雲: remove duplicated question
edit(40, '<div class="takeaway">想一想:日常使用情境與下一次使用時刻</div>', '')
edit(40, '想一想:日常使用情境與下一次使用時刻', '想一想：你的日常使用情境與下一次使用時刻是什麼？')
edit(40, '需要網路連線；手機參與網址於發布後提供。', '將這份共創的靈感帶回生活。')
# Closing uses the user's chosen words only; no source-analysis flow.
S[44] = make('closing future-teachers', '給未來的老師', '<div class="closing-layout"><figure class="closing-illustration"><img src="images/closing-teacher-exploration.png" alt="藍綠色插畫：老師陪伴孩子在戶外觀察葉片、記錄發現，一起探索自然"></figure><div class="closing-message"><p>今天，用它探索自己感興趣的事；<br>明天，用它整理生活裡的發現；<br>未來，用它為學生設計更多理解世界的方式。</p><p class="closing-wish"><strong>願你持續做一個有好奇心的學習者，<br>也成為願意陪學生一起探索的老師。</strong></p></div></div>')
N[44] = '送給臺南教育大學同學：將今天的工具體驗，帶進自己的學習、生活與未來教學。'

# More approachable prompts before concept analysis and learning goals.
edit(22, '<div class="deco-line"></div>', '<div class="deco-line"></div><div class="dialogue-prompts">' + '<div class="prompt"><div class="prompt-top"><span>單元重點</span><button class="copy" data-copy="unit-key-points">複製提示詞</button></div><p id="unit-key-points">幫我整理〔第一單元〕的重點。</p></div><div class="prompt"><div class="prompt-top"><span>學生容易混淆的概念</span><button class="copy" data-copy="unit-misconceptions">複製提示詞</button></div><p id="unit-misconceptions">〔第一單元〕有哪些學生容易混淆的概念？請提供生活例子幫助說明。</p></div>')
edit(22, '<div class="takeaway">分析五要素', '</div><div class="takeaway">分析五要素')

# Keep the supplied mobile screenshot intact, alongside slide 30 steps.
mobile_steps = re.search(r'<ul class="points">.*?</ul>', S[38], re.S).group(0)
mobile_figure = '<figure class="mobile-screen"><a href="images/notebook-mobile-home.png" target="_blank" rel="noopener noreferrer" aria-label="放大手機版 Gemini Notebook 截圖"><img src="images/notebook-mobile-home.png" alt="手機版 Gemini Notebook 的筆記本首頁，包含全部、我的筆記本、共用與已下載分頁"></a><figcaption>手機版筆記本首頁 · 點圖放大</figcaption></figure>'
S[38] = S[38].replace(mobile_steps, '<div class="mobile-demo-layout"><div>' + mobile_steps + '</div>' + mobile_figure + '</div>', 1)

instructor_intro = make('bio instructor-intro', '許凱琳 老師', '<div class="bio-layout instructor-layout"><div class="portrait instructor-portrait"><img src="images/teacher-intro.jpg" alt="許凱琳老師"></div><div><p class="lead instructor-role">新北市大豐國小\u3000自然教師</p><ul class="instructor-experience"><li>115 年新北市特殊優良教師・112 年新北市 Super 師獎</li><li>教育部 A1／B3／B5-1 生成式 AI 工作坊合格講師・Gemini 認證講師</li><li>ViewSonic 創新教師獎 TOP 10・Apple Learning Coach／Apple Professional Learning Specialist</li><li>2019–2026 iPad 種子教師</li></ul></div></div>')

new_feature_trial = make('content feature-trial', '試試這些新功能', '<p class="lead">用不同形式來學習</p><p class="feature-intro">在對話中加入一些功能用語，試試不同的輸出方式。</p><div class="feature-spells"><div class="prompt"><div class="prompt-top"><span>試試這句</span><button class="copy" data-copy="feature-spell-0">複製用語</button></div><p id="feature-spell-0">make me a site</p></div><div class="prompt"><div class="prompt-top"><span>試試這句</span><button class="copy" data-copy="feature-spell-1">複製用語</button></div><p id="feature-spell-1">輸出成 DOCX</p></div><div class="prompt"><div class="prompt-top"><span>試試這句</span><button class="copy" data-copy="feature-spell-2">複製用語</button></div><p id="feature-spell-2">輸出成 PPTX</p></div><div class="prompt"><div class="prompt-top"><span>試試這句</span><button class="copy" data-copy="feature-spell-3">複製用語</button></div><p id="feature-spell-3">輸出成 TXT</p></div></div><div class="takeaway feature-question">下了咒語會怎麼樣呢？</div>')

prep_transition = make('emphasis prep-transition', '用 Gemini Notebook 來進行備課', '<p class="big-statement">我們該怎麼做呢？</p><p class="lead">帶著一個教材單元，開始設計一堂課。</p><div class="flow"><span>準備教材</span><i>→</i><span>分析重點</span><i>→</i><span>擬定目標</span><i>→</i><span>設計評量與教案</span></div>')

app_reflection = make('content app-reflection', '在 App 裡，下一步怎麼做？', '<p class="lead">App 裡有相機、有錄音，也能新增來源。</p><div class="cards app-reflection-cards"><article><span class="card-num">相機</span><h3>拍下筆記，<br>然後呢？</h3></article><article><span class="card-num">錄音</span><h3>上課錄音，<br>然後呢？</h3></article><article><span class="card-num">新增來源</span><h3>新增來源<br>有沒有更快速？</h3></article></div><div class="takeaway feature-question">這時候，你會想要怎麼做？</div>')

# ---------- order ----------
order = [
    (S[1], N[1]), (instructor_intro, '講師介紹沿用 AI Agent 研習的四項完整經歷。'), (S[4], '先說今天要帶走的三個成果，最後回來對照檢核。'),
    (journey, '今天的六個階段；時間依現場進度調整。'),
    (S[7], N[7]), (S[8], N[8]),
    (why_nb, '先釐清 Gemini 與 Notebook 的分工：找靈感用 Gemini，根據教材備課用 Notebook。'),
    (plan, '圖中方案與額度為原檔內容，課堂上依當日官方資料確認。'),
    (S[11], N[11]),
    (feed, '核心教材由老師親自放入；補充來源搜尋後要判斷再加入。'),
    (S[14], N[14]), (S[16], N[16]), (S[17], N[17]), (S[18], N[18]), (S[19], N[19]),
    (new_feature_trial, '讓學員在對話中試用 make me a site 或輸出成 DOCX／PPTX／TXT，觀察帳號當場回應與產出；這是探索任務，不保證所有帳號都能直接產生檔案。'),
    (prep_transition, '從自由探索切換到教師備課：先提出我們該怎麼做，再帶出教材、目標、評量與教案流程。'),
    (S[21], N[21]), (S[22], N[22]), (S[23], N[23]), (S[24], N[24]),
    (S[26], N[26]), (S[27], N[27]), (S[28], N[28]),
    (branches, '完成的教案是樹幹：往學生長出媒材，往老師長出說課簡報。'),
    (S[30], N[30]), (S[31], N[31]), (S[33], N[33]), (S[34], N[34]), (S[36], N[36]),
    (S[37], N[37]), (S[38], N[38]), (app_reflection, '接在手機操作後，讓學員思考相機、錄音與快速新增來源的下一步，再進入文字雲分享。'), (S[40], N[40]), (S[42], N[42]), (S[44], N[44]),
]

new_secs, new_notes, toc = [], [], []
for i, (sec, note) in enumerate(order):
    sec = re.sub(r'<span class="time">.*?</span>', '', sec)
    t = title_of(sec)
    sec = re.sub(r'aria-label="[^"]*"', f'aria-label="第{i+1}頁 {t}"', sec, count=1)
    # Keep theme assignment in the builder so subsequent rebuilds retain backgrounds.
    if any(word in t for word in ('手機', 'iPad', '文字雲', '生活')):
        theme = 'bg-mobile'
    elif any(word in t for word in ('自由', '主題', '起點', '對話與整理', '形式')):
        theme = 'bg-explore'
    else:
        theme = 'bg-lesson'
    sec = re.sub(r'class="slide ([^"]+)"', lambda mm: 'class="slide ' + mm.group(1) + ' ' + theme + '"', sec, count=1)
    # Match the full-scene illustration + dark gradient mode from the AI Agent deck.
    scene_backgrounds = {
        '在 App 裡，下一步怎麼做？': ('classroom-ai', 'strong'),
        '用 Gemini Notebook 來進行備課': ('desk-folders', 'hero'),
        '試試這些新功能': ('teacher-lab', 'strong'),
        '今天的旅程：從資料走到教案': ('sunrise-road', 'strong'),
        '備課工作區的三大核心支柱': ('teacher-lab', 'strong'),
        '暖身：自由主題自主學習': ('field-reading', 'hero'),
        '建立我的主題筆記本': ('desk-folders', 'normal'),
        '自主學習 起點': ('teacher-lab', 'strong'),
        '休息一下': ('field-reading', 'hero'),
        '依格式完成教案': ('checklist-papers', 'strong'),
        'AI 提案，教師決策': ('teacher-robot-hand', 'strong'),
        '從教案長出枝葉': ('field-reading', 'strong'),
        '一項學習媒材': ('desk-folders', 'strong'),
        '說課簡報展示': ('teacher-lab', 'strong'),
        '手機與 iPad 行動同步體驗': ('classroom-ai', 'normal'),
        '自己拿起手機操作': ('desk-folders', 'normal'),
        '文字雲：生活裡的下一次使用': ('thumbs-up', 'normal'),
    }
    if t in scene_backgrounds:
        asset, intensity = scene_backgrounds[t]
        sec = re.sub(r'class="slide ([^"]+)"', lambda mm: 'class="slide ' + mm.group(1) + ' scene-bg" data-bg-style="' + intensity + '" style="--scene-image:url(images/backgrounds/agent/' + asset + '.webp)"', sec, count=1)
    new_secs.append(sec)
    new_notes.append(note)
    toc.append(f'<button data-go="{i}">{i+1:02d} {t}</button>')

# notes cleanup: no minute references
new_notes = [re.sub(r'起訖時間以現場為準。?', '', n) for n in new_notes]

# ---------- assemble ----------
main_start = s.find('<main class="slides-wrapper">') + len('<main class="slides-wrapper">')
main_end = s.find('</main>')
s2 = s[:main_start] + ''.join(new_secs) + s[main_end:]
s2 = re.sub(r'(<div class="dialog-body toc">).*?(</div>)', lambda mm: mm.group(1) + ''.join(toc) + mm.group(2), s2, count=1, flags=re.S)
s2 = s2.replace(m.group(0), 'const notes=' + json.dumps(new_notes, ensure_ascii=False) + ';')

css = ('.journey{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:10px}'
       '.journey article{background:white;border:1px solid #dce9df;border-radius:18px;padding:20px 22px;box-shadow:0 10px 30px #1c493808}'
       '.journey p{font-size:18px;color:var(--text-secondary);margin-top:6px}'
       '.compare{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:6px}'
       '.compare article{background:white;border:1px solid #dce9df;border-radius:18px;padding:22px 26px;box-shadow:0 10px 30px #1c493808;display:flex;flex-direction:column}'
       '.compare .cmp-a{border-top:6px solid var(--accent-2)}.compare .cmp-b{border-top:6px solid var(--accent-3)}'
       '.compare h3{font-size:26px}.cmp-sub{color:var(--text-secondary);font-size:17px;margin-top:2px}'
       '.compare ul{list-style:none;margin:14px 0;display:flex;flex-direction:column;gap:10px;flex:1}'
       '.compare li{font-size:19px;line-height:1.5;padding-bottom:8px;border-bottom:1px dashed #dce9df}'
       '.compare li b{display:inline-block;min-width:5.2em;color:var(--accent-1)}.compare li b:empty{display:none}'
       '.cmp-foot{background:#fff7e9;color:#635035;border-radius:10px;padding:10px 14px;font-size:17px;font-weight:700}'
       '.checks{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:8px 24px;margin-bottom:6px}'
       '.checks li{font-size:19px}.checks li::before{content:"☐ ";color:var(--accent-1);font-weight:700}'
       '@media(max-width:800px){.journey,.compare,.checks{grid-template-columns:1fr}.compare li{font-size:17px}}')
s2 = s2.replace('</style>', css + '</style>', 1)

s2 = s2.replace('</head>', '<link rel="stylesheet" href="backgrounds.css"></head>', 1)
open(out, 'w', encoding='utf8').write(s2)
print('slides:', len(new_secs))
for b in toc: print(b)
