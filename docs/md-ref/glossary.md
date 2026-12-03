# Making Content Usable for People with Cognitive and Learning Disabilities の用語集

World Wide Web Consortium（以下「W3C」という。）は、ウェブの標準を作る団体である。W3C の Cognitive and Learning Disabilities Accessibility Task Force は、Making Content Usable for People with Cognitive and Learning Disabilities（以下「COGA」という。）という文書を作った。この用語集は、COGA を訳すときに使う。版は 1（2026-11-15）である。作り方は [docs/translation/standard/glossary.md](../../docs/translation/standard/glossary.md) にまとめている。

Web Content Accessibility Guidelines（以下「WCAG」という。）の日本語訳には、ウェブアクセシビリティ基盤委員会（以下「WAIC」という。）による訳がある。W3C の Web Accessibility Initiative（以下「W3C WAI」という。）も、解説の資料の日本語訳を公開している。

訳語は次の順に決めた。

- WAIC の WCAG 2.2 の訳に訳語がある語は、その訳語を使う。2.2 になければ 2.1、W3C WAI の日本語訳の順に探す。
- 既存の訳語を使わない語は、その理由を根拠の列に書く。
- 既存の訳がない語には、日本の技術者が使う語か、医療の分野で使われている語を当てる。片仮名で定着した語は片仮名で、英字で書くのが普通の語は英字で書く。
- 略語は、初出で訳語の後に括弧で添える（公用文 Ⅰ-6-ク）。

英語の列に「、」で並べた語は、同じ訳語で訳す。

| 英語 | 訳語 | 根拠 | 注記 |
|---|---|---|---|
| Age Related Forgetfulness | 加齢に伴う物忘れ | 既存の訳はない。§7 の定義の内容を表す語にした。 | 健康な加齢の範囲で起きる記憶の衰えを指す。認知症の物忘れとは区別する。別名の Age Appropriate Forgetfulness と Age Related Memory Loss も、この訳語で訳す。 |
| Alternative and Augmentative Communication System、AAC | 拡大・代替コミュニケーション | 既存の WAIC の訳はない。特別支援教育やリハビリテーションの分野で、AAC の訳語として使われている語を当てた。 | 一般には Augmentative and Alternative Communication の語順で呼ぶ。COGA は前後を入れ替えて書いているが、指すものは同じである。話し言葉を補う手段や、話し言葉に代わる手段を指し、シンボル、画像、テキストを使う。初出では「拡大・代替コミュニケーション（AAC）」と書き、話し言葉を補うか代える手段であることを添える。System は文脈に合わせて「手段」か「システム」と訳す。 |
| Anxiety Disorders | 不安障害 | 既存の WAIC の訳はない。精神疾患の診断・統計マニュアル 第5版（Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition。以下「DSM-5」という。）は、米国精神医学会が作った診断基準である。DSM-5 の日本語版は、Anxiety Disorders に当たる章を「不安症群／不安障害群」としている。COGA は Disorder を名前に残しているので、「障害」の形を選んだ。 | 診断名である。日常の「不安」と区別する。 |
| Attention Deficit (Hyperactivity) Disorder、AD(H)D | 注意欠陥（多動性）障害 | WAIC の訳語「注意欠陥障害」と「注意欠陥・多動性障害」を、原文と同じく括弧でまとめた（[WAIC WCAG 2.1 解説書 2.2.4](https://waic.jp/translations/WCAG21/Understanding/interruptions.html)、[WAIC WCAG 2.2 解説書 2.2.2](https://waic.jp/translations/WCAG22/Understanding/pause-stop-hide.html)、[W3C WAI アクセシビリティ原則（日本語訳）](https://www.w3.org/WAI/fundamentals/accessibility-principles/ja)）。 | 原文の括弧は、多動を伴わない注意欠陥障害（ADD）も含めることを示す。訳語の括弧も同じ意味で使う。初出では「注意欠陥（多動性）障害（AD(H)D）」と書く。 |
| Autistic | 自閉スペクトラム | 既存の WAIC の訳はない。COGA は、診断名の autism spectrum disorder を別名に回し、Autistic を見出しに選んでいる。訳語も、診断名の「自閉スペクトラム症」から「症」を除いた形にした。 | Autistic は形容詞である。COGA は Autistic people のように、特性を先に置く書き方を選んでいる。訳文では「自閉スペクトラムの人」と訳す。別名は次のように訳す。<br>- autism spectrum disorder：自閉スペクトラム症<br>- ASD：自閉スペクトラム症（ASD）<br>- autism：自閉症<br>- asperger syndrome：アスペルガー症候群<br>- pervasive developmental disorder：広汎性発達障害 |
| Brain Injury | 脳損傷 | 既存の WAIC の訳はない。医療の分野で使われている語を当てた。 | 外傷性脳損傷（TBI）と後天性脳損傷（ABI）を含む上位の語である。 |
| Traumatic Brain Injury、TBI | 外傷性脳損傷 | 既存の WAIC の訳はない。医療の分野で使われている語を当てた。 | 初出では「外傷性脳損傷（TBI）」と書く。 |
| Cognitive and Learning Disabilities | 認知障害及び学習障害 | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 3.2.6](https://waic.jp/translations/WCAG22/Understanding/consistent-help.html)、[WAIC WCAG 2.2 WCAG 2 の背景](https://waic.jp/translations/WCAG22/#background-on-wcag-2)）。 | 日本の「学習障害」は、読み書きや計算に限った困難を指すことが多い。COGA の learning disability は、日本の学習障害より広い。英国の learning disability は、知的障害に近い意味である。COGA の定義も、この地域差に触れている。意味の範囲は、§7 の定義の訳で読み手に示す。 |
| cognitive disability | 認知障害 | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 3.3.8](https://waic.jp/translations/WCAG22/Understanding/accessible-authentication-minimum.html)、[WAIC WCAG 2.2 WCAG 2 の背景](https://waic.jp/translations/WCAG22/#background-on-wcag-2)）。 | 医学の「認知障害」は、認知症などで認知機能が下がった状態を指すことが多い。COGA の定義は、cognitive disability の意味が地域によって違うとしている。意味の範囲は、§7 の定義の訳で読み手に示す。 |
| learning disability | 学習障害 | WAIC の訳を使う（[WAIC WCAG 2.2 概要](https://waic.jp/translations/WCAG22/#abstract)、[WAIC WCAG 2.2 WCAG 2 の背景](https://waic.jp/translations/WCAG22/#background-on-wcag-2)）。 | Cognitive and Learning Disabilities の注記と同じ地域差がある。意味の範囲は、§7 の定義の訳で読み手に示す。 |
| intellectual disability | 知的障害 | WAIC の訳を使う（[WAIC WCAG 2.1 解説書 3.3.5](https://waic.jp/translations/WCAG21/Understanding/help.html)）。 | |
| specific learning disability | 限局性学習障害 | 既存の WAIC の訳はない。DSM-5 の日本語の病名「限局性学習症／限局性学習障害」のうち、learning disability の訳語「学習障害」とそろう形を選んだ。 | 読み、書き、計算など、特定の領域に限った困難を指す。日本の「学習障害」は、この意味で使うことが多い。 |
| dyslexia | ディスレクシア | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 3.3.8](https://waic.jp/translations/WCAG22/Understanding/accessible-authentication-minimum.html)、[W3C WAI アクセシビリティ原則（日本語訳）](https://www.w3.org/WAI/fundamentals/accessibility-principles/ja)）。 | WAIC は reading disabilities に「読字障害」を当て、ディスレクシアをその一つとしている（[WAIC WCAG 2.1 解説書 3.1.5](https://waic.jp/translations/WCAG21/Understanding/reading-level.html)）。訳文では、dyslexia と reading disability を別の訳語で訳す。 |
| Early Stage Dementia | 初期の認知症 | 既存の WAIC の訳はない。医療の分野で使われている語を当てた。 | 初期の認知症の症状は、認知症と診断される前に出ていることもある。 |
| Easy to Understand Language | 理解しやすい言葉 | 既存の訳はない。clear に「分かりやすい」を当てたので、understand には「理解」を当てて訳し分けた。 | 別名の easy reading、easy to read、easy to understand も、この訳語で訳す。別名の plain language は、別の行の「平易な言葉遣い」と訳す。日本の「やさしい日本語」は、日本語を母語としない人に向けた取り組みで、この語とは別のものを指す。 |
| plain language | 平易な言葉遣い | WAIC の訳を使う（[WAIC WCAG 2.1 解説書 3.1.5](https://waic.jp/translations/WCAG21/Understanding/reading-level.html)）。 | 米国政府の Plain Language の取り組みの名前としても使われる。 |
| Executive Function | 実行機能 | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 1.3.6](https://waic.jp/translations/WCAG22/Understanding/identify-purpose.html)、[WAIC WCAG 2.2 解説書 2.2.6](https://waic.jp/translations/WCAG22/Understanding/timeouts.html)）。 | 計画、作業の整理、時間の管理などを行う認知の働きを指す。経営の「エグゼクティブ」とは関係がない。技術者は「実行」をプログラムの実行と取りやすい。本文の初出では「実行機能（計画や時間の管理などを行う認知の働き）」と書く。 |
| Interactive Voice Response、IVR | 自動音声応答 | 既存の WAIC の訳はない。電話の自動応答の仕組みを指す語として、通信の分野で使われている語を当てた。 | 電話のキー操作や音声で、自動応答のシステムを操作する仕組みを指す。初出では「自動音声応答（IVR）」と書く。 |
| Memory Impairment | 記憶障害 | 既存の WAIC の訳はない。医療の分野で使われている語を当てた。 | 人の記憶の障害を指す。memory を記憶装置の意味に取ると、意味が変わる。 |
| working memory | 作業記憶 | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 3.3.7](https://waic.jp/translations/WCAG22/Understanding/redundant-entry.html)）。心理学では、この記憶をワーキングメモリーとも呼ぶ。記憶装置と取り違えにくい WAIC の訳を選んだ。 | 処理している間、情報を保っておく記憶を指す。 |
| short-term memory | 短期記憶 | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 2.4.11](https://waic.jp/translations/WCAG22/Understanding/focus-not-obscured-minimum.html)、[W3C WAI アクセシビリティ原則（日本語訳）](https://www.w3.org/WAI/fundamentals/accessibility-principles/ja)）。 | |
| long-term memory | 長期記憶 | 既存の WAIC の訳はない。short-term memory の「短期記憶」と対になる心理学の用語を当てた。 | |
| Mental Health | メンタルヘルス | 既存の WAIC の訳はない。日本でも片仮名で定着している語を当てた。 | mental health impairment は「メンタルヘルスの不調」と訳す。 |
| Mild Cognitive Impairment、MCI | 軽度認知障害 | 既存の WAIC の訳はない。医療の分野で使われている語を当てた。 | cognitive disability の訳語「認知障害」と字面が重なる。初出では「軽度認知障害（MCI）」と書く。COGA の定義によると、MCI を加齢に伴う物忘れと認知症の間の段階とする見方がある。また、MCI の人の多くは認知症にならないとも書いている。 |
| Neurodiversity | ニューロダイバーシティー | 既存の WAIC の訳はない。日本でも片仮名で使われている語を当てた。語末の長音は、公用文の外来語の表記に従って「ー」を付ける。 | COGA の §7 では、脳の働き方と、情報の解釈の仕方が人によって違うことを指す語である。読み手に知られていない語なので、初出では「ニューロダイバーシティー（脳の働き方や情報の解釈の仕方が、人によって違うこと）」と書く。 |
| Voice User Interfaces、VUI | 音声ユーザーインターフェース | 既存の WAIC の訳はない。「インターフェース」の表記は、docs/translation/standard/review.md の「ルール」の表にある（Ⅱ-3-ア、イ の行）。訳語は、この表記と user の訳語「ユーザー」に合わせた。 | 初出では「音声ユーザーインターフェース（VUI）」と書く。別名の Conversational interfaces は「対話型インターフェース」と訳す。 |
| Objective | 目標 | 既存の訳はない。WAIC は purpose に「目的」を当てている（[WAIC WCAG 2.2 1.3.6](https://waic.jp/translations/WCAG22/#x1-3-6-identify-purpose)）。purpose と訳し分けるため、「目標」を当てた。 | COGA の八つの Objective を指す。§5 の Test Objectives は「テストの目標」と訳す。WAIC は解説書の Goal にも「目標」を当てている。COGA の goal（9回）は「狙い」と訳し、Objective と訳し分ける。 |
| User Story | ユーザーストーリー | W3C WAI の日本語訳を使う（[W3C WAI デザインのヒント（日本語訳）](https://www.w3.org/WAI/tips/designing/ja)、[W3C WAI 文章作成のヒント（日本語訳）](https://www.w3.org/WAI/tips/writing/ja)）。 | アジャイル開発のユーザーストーリーと同じ形である。COGA は As a user with ..., I need ... の形で書く。 |
| User Need | ユーザーニーズ | WAIC は「利用者のニーズ」と訳している（[WAIC WCAG 2.2 概要](https://waic.jp/translations/WCAG22/#abstract)）。user に「ユーザー」を当てたので、それに合わせた。 | §4 のパターンの小見出しと、付録 A の見出しに使う。§3 では本文の語として出る。 |
| Pattern | パターン | 既存の訳はない。技術者がデザインパターンの意味で使う、定着した片仮名語を当てた。 | デザインパターンの意味で、日常の「模様」とは別の意味である。 |
| Design Guide | デザインガイド | 既存の訳はない。片仮名で定着した語を当てた。 | §4 の見出しである。 |
| What to Do | 何をすればよいか | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 3.3.8](https://waic.jp/translations/WCAG22/Understanding/accessible-authentication-minimum.html)）。 | パターンの小見出しである。WCAG 2.2 解説書の要約欄の見出しと同じ英語である。 |
| How it Helps | どう役立つか | 既存の訳はない。What to Do の「何をすればよいか」と同じ疑問の形にそろえた。 | パターンの小見出しである。 |
| Getting Started | 始め方 | 既存の訳はない。パターンを取り入れるときの最初の作業を示す見出しなので、「始め方」とした。 | パターンの小見出しである。 |
| More Details | 詳細 | 既存の訳はない。技術ドキュメントの見出しで使われている語を当てた。 | パターンの小見出しである。 |
| Examples | 例 | WAIC は「事例」と訳している（[WAIC WCAG 2.2 解説書 3.3.8](https://waic.jp/translations/WCAG22/Understanding/accessible-authentication-minimum.html)）。COGA の Examples には、Use: と Avoid: で示す作例が多く入る。実際の事例に限らないので、「例」を当てた。 | パターンの小見出しである。 |
| Related User Story | 関連するユーザーストーリー | User Story の訳語に合わせた。 | パターンの User Need の直後に置く1行の書き出しで、「Related User Story: ...」の形を取る。 |
| Use: | 使う例： | 既存の訳はない。Avoid: の「避ける例：」と対にして、どちらの例かが見出しで分かる形にした。 | Avoid: と対になる例の見出しである。 |
| Avoid: | 避ける例： | 既存の訳はない。Use: の「使う例：」と対にした。 | Use: と対になる例の見出しである。 |
| Persona | ペルソナ | WAIC の訳を使う（[WAIC WCAG 2.2 補助文書](https://waic.jp/translations/WCAG22/#wcag-2-2-supporting-documents)、[WAIC WCAG 2.2 解説書 2.3.3](https://waic.jp/translations/WCAG22/Understanding/animation-from-interactions.html)）。 | |
| Scenario | シナリオ | 既存の訳はない。片仮名で定着した語を当てた。 | §6 で、ペルソナごとに挙げる利用の場面を指す。 |
| Use Case | ユースケース | 既存の訳はない。片仮名で定着した語を当てた。 | §6 の見出し Use Cases / Personas に使う。 |
| Help Users Understand What Things are and How to Use Them | 何がどういうもので、どう使うかを、ユーザーが理解できるようにする | 既存の訳はない。user と understand の訳語を使った。What things are は、サイト、ページ、コントロールなどが何であるかを指す。範囲を限らないよう、「何がどういうものか」とした。 | Objective 1 である。 |
| Help Users Find What They Need | ユーザーが、必要なものを見つけられるようにする | 既存の訳はない。user の訳語を使った。 | Objective 2 である。 |
| Use Clear and Understandable Content | 明確で理解しやすいコンテンツを使う | W3C WAI の日本語訳「明確で理解しやすいコンテンツを使用」に合わせた（[W3C WAI 文章作成のヒント（日本語訳）](https://www.w3.org/WAI/tips/writing/ja)）。clear の訳語「分かりやすい」を当てると、「分かりやすく理解しやすい」と意味が重なるので、この名前では「明確」を使う。 | Objective 3 である。 |
| Help Users Avoid Mistakes and Know How to Correct Them | ユーザーがミスを避け、直し方が分かるようにする | 既存の訳はない。user と mistake の訳語を使った。 | Objective 4 である。 |
| Help Users Focus | ユーザーが集中できるようにする | 既存の訳はない。focus の訳語「集中」を使った。 | Objective 5 である。キーボードの「フォーカス」とは別の意味である。 |
| Ensure Processes Do Not Rely on Memory | 記憶に頼らないプロセスにする | 既存の訳はない。process と memory の訳語を使った。 | Objective 6 である。 |
| Provide Help and Support | ヘルプとサポートを提供する | 既存の訳はない。help と support の訳語を使った。 | Objective 7 である。 |
| Support Adaptation and Personalization | 適応とパーソナライズをサポートする | 既存の訳はない。adaptation、personalization、support の訳語を使った。 | Objective 8 である。 |
| clear、clearly | 分かりやすい | W3C WAI の日本語訳は「明確」としている（[W3C WAI 文章作成のヒント（日本語訳）](https://www.w3.org/WAI/tips/writing/ja)）。COGA の clear は、Use clear words のように、読み手が理解しやすいことを指す。「明確」では意味がずれる箇所があるので、「分かりやすい」を当てた。 | 副詞の clearly は「分かりやすく」と訳す。Objective 3 の名前に限り、「明確」と訳す。 |
| content | コンテンツ | WAIC の訳を使う（[WAIC WCAG 2.2 用語集](https://waic.jp/translations/WCAG22/#dfn-content)）。 | 目次の table of contents とは別の語である。 |
| control | コントロール | WAIC の訳を使う（[WAIC WCAG 2.2 1.1.1](https://waic.jp/translations/WCAG22/#x1-1-1-non-text-content)）。 | ボタンなど、画面の部品を指す。制御の意味の control は、名詞も動詞も「制御」と訳す（WAIC の 1.4.2 音声の制御）。stay in control のような箇所は、ユーザーが自分で判断して決められることを指す。この意味の箇所は、「自分で決められる」のように、句全体を文脈に合わせて訳す。 |
| user | ユーザー | WAIC は「利用者」、W3C WAI の日本語訳は「ユーザー」と書く（[WAIC WCAG 2.2 用語集](https://waic.jp/translations/WCAG22/#dfn-user-controllable)）。「ユーザー」は、技術者が設計書で使う語である。User Story と User Need の訳語ともそろうので、この語を当てた。 | |
| help | ヘルプ | WAIC の訳を使う（[WAIC WCAG 2.2 3.3.5](https://waic.jp/translations/WCAG22/#x3-3-5-help)、[WAIC WCAG 2.2 3.2.6](https://waic.jp/translations/WCAG22/#x3-2-6-consistent-help)）。 | 機能やサービスとしての help を指す（Provide Human Help、Make it Easy to Find Help and Give Feedback）。Objective の名前の Help Users ... は、「ユーザーが〜できるようにする」と訳す。それ以外の動詞の help は「助ける」と訳す。「〜に役立つ」の意味の箇所は「役立つ」と訳す。 |
| support | サポート | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 3.2.6](https://waic.jp/translations/WCAG22/Understanding/consistent-help.html)）。 | 動詞の support は「サポートする」と訳す。WAIC は「支援」を assistance（入力支援）と assistive technology（支援技術）に当てている。 |
| assistance | 支援 | WAIC の訳を使う（[WAIC WCAG 2.2 3.3](https://waic.jp/translations/WCAG22/#x3-3-input-assistance)）。 | support の訳語「サポート」と訳し分ける。 |
| page | ページ | WAIC は web page を「ウェブページ」と訳している（[WAIC WCAG 2.2 用語集](https://waic.jp/translations/WCAG22/#dfn-web-page-s)）。COGA の PDF から取ったテキストで数えると、page は219回出る。そのうち web page は27回である。page だけで書く箇所が大半なので、「ページ」を当てた。 | web page は「ウェブページ」と訳す。 |
| site | サイト | WAIC は web site を「ウェブサイト」と訳している（[WAIC WCAG 2.2 補助文書](https://waic.jp/translations/WCAG22/#wcag-2-2-supporting-documents)）。COGA の PDF から取ったテキストで数えると、site は187回出る。そのうち web site は68回である。site だけで書く箇所が大半なので、「サイト」を当てた。 | web site は「ウェブサイト」と訳す。 |
| hierarchy | 階層 | 既存の訳はない。情報設計でサイトの構造を表すときに使う語を当てた。 | |
| step | ステップ | WAIC の訳を使う（[WAIC WCAG 2.2 3.3.8](https://waic.jp/translations/WCAG22/#x3-3-8-accessible-authentication-minimum)）。 | 作業を進める一段を指す。 |
| task | タスク | WAIC の訳を使う（[WAIC WCAG 2.2 用語集](https://waic.jp/translations/WCAG22/#dfn-cognitive-function-test)）。 | |
| process | プロセス | WAIC の訳を使う（[WAIC WCAG 2.2 用語集](https://waic.jp/translations/WCAG22/#dfn-processes)）。 | 目的を果たすための一連のステップを指す。 |
| action | アクション | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 3.2.6](https://waic.jp/translations/WCAG22/Understanding/consistent-help.html)）。 | ユーザーが画面で行う操作と、その操作で起きる処理を指す。 |
| media | メディア | WAIC の訳を使う（[WAIC WCAG 2.2 1.2](https://waic.jp/translations/WCAG22/#x1-2-time-based-media)）。 | |
| login、log in | ログイン | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 3.3.8](https://waic.jp/translations/WCAG22/Understanding/accessible-authentication-minimum.html)）。 | |
| authentication | 認証 | WAIC の訳を使う（[WAIC WCAG 2.2 3.3.8](https://waic.jp/translations/WCAG22/#x3-3-8-accessible-authentication-minimum)）。 | |
| form | フォーム | WAIC の訳を使う（[WAIC WCAG 2.1 解説書 3.3.2](https://waic.jp/translations/WCAG21/Understanding/labels-or-instructions.html)）。 | 入力欄を並べた画面を指す。「形式」の意味の form や、input formats の format とは別の語である。 |
| label | ラベル | WAIC の訳を使う（[WAIC WCAG 2.2 用語集](https://waic.jp/translations/WCAG22/#dfn-labels)）。 | 画面の部品の名前を示す文字を指す。 |
| instructions | 指示 | WAIC の訳は、WCAG 2.0・2.1 の「説明」から、WCAG 2.2 で「指示」に変わった（[WAIC WCAG 2.2 3.3.2](https://waic.jp/translations/WCAG22/#x3-3-2-labels-or-instructions)、[WAIC WCAG 2.1 3.3.2](https://waic.jp/translations/WCAG21/#x3-3-2-labels-or-instructions)）。新しい版の「指示」を当てた。 | ユーザーに操作の手順を示す文を指す。directions（道順）とは別の語である。 |
| feedback | フィードバック | W3C WAI の日本語訳を使う（[W3C WAI デザインのヒント（日本語訳）](https://www.w3.org/WAI/tips/designing/ja)）。 | サイトがユーザーに返す反応（Provide Feedback）と、ユーザーがサイトに意見を送る行為（Give Feedback）の両方に使う。 |
| alternative | 代替 | WAIC の訳を使う（[WAIC WCAG 2.2 用語集](https://waic.jp/translations/WCAG22/#dfn-text-alternative)）。 | |
| familiar | 使い慣れた | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 1.3.6](https://waic.jp/translations/WCAG22/Understanding/identify-purpose.html)）。 | |
| memory | 記憶 | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 3.3.8](https://waic.jp/translations/WCAG22/Understanding/accessible-authentication-minimum.html)）。 | 人の記憶を指す。記憶装置の意味に取ると、意味が変わる。 |
| icon | アイコン | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 1.3.6](https://waic.jp/translations/WCAG22/Understanding/identify-purpose.html)）。 | |
| symbol | シンボル | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 1.3.6](https://waic.jp/translations/WCAG22/Understanding/identify-purpose.html)）。 | 概念を絵や図で表すものを指し、AAC で使うものも含む。パターン Include Symbols and Letters Necessary to Decipher the Words の symbols は、文字に付ける記号を指すので、「記号」と訳す。 |
| search、searchable | 検索 | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 3.3.7](https://waic.jp/translations/WCAG22/Understanding/redundant-entry.html)）。 | searchable は「検索できる」と訳す。 |
| navigation | ナビゲーション | WAIC の訳を使う（[WAIC WCAG 2.2 3.2.3](https://waic.jp/translations/WCAG22/#x3-2-3-consistent-navigation)）。 | サイトやページの中を移動するための仕組みを指す。 |
| navigate | ナビゲート | WAIC の訳を使う（[WAIC WCAG 2.2 2.4](https://waic.jp/translations/WCAG22/#x2-4-navigable)）。 | 動詞として「ナビゲートする」と書く。 |
| interruptions | 割り込み | WAIC の WCAG 2.1 の訳を使う（[WAIC WCAG 2.1 2.2.4](https://waic.jp/translations/WCAG21/#x2-2-4-interruptions)）。WAIC の WCAG 2.2 の訳では「割込み」と書いている（[WAIC WCAG 2.2 2.2.4](https://waic.jp/translations/WCAG22/#x2-2-4-interruptions)）。「公用文における漢字使用等について」は、送り仮名を省く複合語の名詞を挙げている。「割込み」はその中にない。そこで「送り仮名の付け方」の本則に従い、「割り込み」を選んだ。 | |
| distraction | 注意をそらすもの | WAIC の WCAG 2.1 解説書は「注意散漫」と訳している（[WAIC WCAG 2.1 解説書 2.2.4](https://waic.jp/translations/WCAG21/Understanding/interruptions.html)）。COGA の distraction は、Limit Interruptions のパターンや Distractions (User Story) の中では、通知や広告のように注意をそらす物事を指す。状態を表す「注意散漫」では意味がずれるので、別の訳語を当てた。 | 気が散った状態を指す箇所は「気が散ること」と訳す。動詞の distract は「注意をそらす」、形容詞の distracted は「気が散った」と訳す。 |
| focus | 集中 | WAIC の WCAG 2.1 解説書の「集中」を使う（[WAIC WCAG 2.1 解説書 2.2.4](https://waic.jp/translations/WCAG21/Understanding/interruptions.html)）。 | 注意を向け続けることを指す。キーボード操作の対象を示す focus は、WCAG の訳と同じく「フォーカス」と書く（[WAIC WCAG 2.2 2.4.7](https://waic.jp/translations/WCAG22/#x2-4-7-focus-visible)）。§5 の focus groups は「フォーカスグループ」と訳す。 |
| mistake | ミス | WAIC の訳を使う（[WAIC WCAG 2.1 解説書 3.3.6](https://waic.jp/translations/WCAG21/Understanding/error-prevention-all.html)）。 | |
| error | エラー | WAIC の input error の訳「入力エラー」に合わせた（[WAIC WCAG 2.2 用語集](https://waic.jp/translations/WCAG22/#dfn-input-error)）。WAIC は error prevention を「誤り防止」と訳している（[WAIC WCAG 2.2 3.3.4](https://waic.jp/translations/WCAG22/#x3-3-4-error-prevention-legal-financial-data)）。 | COGA は mistake と error を並べて使う。mistake は「ミス」、error は「エラー」と訳し分ける。 |
| undo | 元に戻す | 既存の訳はない。オペレーティングシステムやアプリケーションのメニューで使われている語を当てた。 | 見出しの Undo (User Story) も「元に戻す」と訳す。 |
| critical path | クリティカルパス | 既存の訳はない。技術者に定着した片仮名語を当て、初出で説明を付ける（公用文 Ⅱ-3-ウ）。 | COGA では、作業を終えるのに欠かせないステップの並びを指す。プロジェクト管理の「クリティカルパス」とは意味が違うので、初出で「クリティカルパス（作業を終えるのに欠かせないステップの並び）」と書く。 |
| chunk | まとまり | 既存の訳はない。テキストやメディアを分けた一つ一つの部分を指す。読み手に向けたコンテンツの単位なので、データの「チャンク」と取り違えにくい和語を当てた。 | 動詞の chunk と名詞の chunking は「まとまりに分ける」「まとまりに分けること」と訳す。 |
| personalization | パーソナライズ | WAIC の訳を使う（[WAIC WCAG 2.2 解説書 1.3.6](https://waic.jp/translations/WCAG22/Understanding/identify-purpose.html)）。 | |
| adaptation、adapt | 適応 | WAIC の訳を使う（[WAIC WCAG 2.2 1.3](https://waic.jp/translations/WCAG22/#x1-3-adaptable)）。 | ユーザーが自分の必要に合わせて、インターフェースやコンテンツを変えることを指す。日常の「適応」は、自分が環境に合わせて変わることを指すので、向きが逆になる。訳文では「コンテンツの適応」「表示を適応させる」のように、変える対象を目的語にして書く。 |
| simplification | 簡略化 | W3C WAI の日本語訳を使う（[W3C WAI アクセシビリティ原則（日本語訳）](https://www.w3.org/WAI/fundamentals/accessibility-principles/ja)）。 | simplified version は「簡略版」と訳す。 |
| API | API | 既存の訳はない。英字で書くのが普通の語なので、英字のまま書く。 | 本文の初出では「Application Programming Interface（API）」と書く。 |
| extension | 拡張機能 | 既存の訳はない。ブラウザーの機能の名前として使われている語を当てた。 | ブラウザーの拡張機能を指す。 |
| voice menu | 音声メニュー | 既存の訳はない。自動音声応答（IVR）の案内を指す語として、通信の分野で使われている語を当てた。 | IVR で、番号を押して選ぶ音声の案内を指す。 |
| directions | 道順 | 既存の訳はない。COGA の directions は、主に目的地までの道案内を指す（Provide Help with Directions）。 | directions は、instructions と取り違えやすい語である。following directions のように、指示に従う意味で使う箇所は、instructions と同じく「指示」と訳す。cardinal directions のように方位や方向を指す箇所は、「方位」「方向」と訳す。 |
| cognitive stress | 認知的ストレス | 既存の訳はない。stress には定着した片仮名語の「ストレス」を当てた。 | WAIC は cognitive load に「認知負荷」を当てている（[WAIC WCAG 2.2 解説書 3.3.8](https://waic.jp/translations/WCAG22/Understanding/accessible-authentication-minimum.html)）。load と stress は別の語で、訳し分ける。 |
| purpose | 目的 | WAIC の訳を使う（[WAIC WCAG 2.2 1.3.6](https://waic.jp/translations/WCAG22/#x1-3-6-identify-purpose)）。 | Objective の訳語「目標」と訳し分ける。 |
