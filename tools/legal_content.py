"""共通のプライバシーポリシー・お問い合わせの本文と、トップページの文言 HOME（5言語。簡体字は繁体字から t2s.py で作る）。
各ページは [見出し, 説明文（meta description）, 本文の HTML]。直したら python3 tools/build_site.py を実行する。
"""
C = {
  'ja': {
    'privacy-policy.html': ['プライバシーポリシー', '本サイト「Games」のプライバシーポリシーです。Cookie、広告配信、アクセス解析、学習データの保存について記載しています。', """
<p>Games（このサイトで公開しているトレーナーと記事。以下「当サイト」）では、利用者のプライバシーを尊重し、個人情報および利用情報の適切な保護に努めます。</p>

<h2>1. 取得する情報について</h2>
<p>当サイトでは、アクセス時にIPアドレス、ブラウザ情報、Cookie等の情報が、広告配信事業者などによって自動的に取得される場合があります。</p>
<p>当サイトには入力フォームはなく、氏名・メールアドレスなどの個人情報を当サイトが直接取得することはありません。</p>

<h2>2. 利用目的</h2>
<p>取得した情報は、当サイトの運営、改善、不具合対応、利用状況の分析、広告配信の最適化のために利用します。</p>

<h2>3. Cookieの使用について</h2>
<p>当サイトでは、利便性向上、利用状況の把握、広告配信のためにCookieを使用する場合があります。Cookieにより氏名、住所、メールアドレス、電話番号などの個人を特定する情報が直接取得されることはありません。</p>
<p>利用者はブラウザ設定によりCookieを無効にできますが、その場合は一部機能が利用しづらくなることがあります。</p>

<h2>4. 学習データの保存について</h2>
<p>各トレーナーの成績・復習リスト・設定は、利用者の端末内（ブラウザのローカルストレージ）にのみ保存され、当サイトや第三者のサーバーに送信されることはありません。保存したデータは、各トレーナーの設定画面にある学習記録の削除・「設定を初期値に戻す」、またはブラウザのサイトデータの削除により消去できます。</p>
<p>また、オフラインでも利用できるよう、Service Worker によりページやデザインのファイルを端末内に一時保存します。</p>

<h2>5. 広告配信について</h2>
<p>当サイトは、第三者配信の広告サービス（Google AdSense）を利用する、または今後利用する場合があります。</p>
<p>Googleなどの第三者配信事業者は、Cookieを使用して、ユーザーの過去のアクセス情報に基づき、適切な広告を表示することがあります。</p>
<p>Googleが広告Cookieを使用することで、ユーザーが当サイトや他のサイトにアクセスした際の情報に基づいて、Googleおよびそのパートナーが適切な広告を表示できるようになります。</p>
<p>ユーザーは、<a href="https://adssettings.google.com/" target="_blank" rel="noopener noreferrer">Googleの広告設定</a>によりパーソナライズド広告を無効にできます。また、<a href="https://www.aboutads.info/" target="_blank" rel="noopener noreferrer">aboutads.info</a> にアクセスすることで、第三者配信事業者によるパーソナライズド広告向けCookieを無効にすることもできます。</p>
<p>欧州経済領域（EEA）・英国・スイスの利用者には、法令で必要な場合、広告用Cookieを使用する前に同意を求めます。</p>
<p>Googleの広告におけるCookieの取り扱いについては、<a href="https://www.google.co.jp/policies/technologies/ads/" target="_blank" rel="noopener noreferrer">Googleの広告ポリシー</a>をご確認ください。</p>

<h2>6. アクセス解析について</h2>
<p>当サイトでは、アクセス解析ツールを利用する場合があります。これらのツールはトラフィックデータ収集のためにCookieを使用することがあります。</p>

<h2>7. 免責事項</h2>
<p>免責事項は、<a href="./terms.html" data-tab="0">利用規約</a>をご確認ください。</p>

<h2>8. 外部リンクについて</h2>
<p>当サイトには外部サイトへのリンクが含まれる場合があります。リンク先サイトで提供される情報、サービス等について当サイトは責任を負いません。</p>

<h2>9. プライバシーポリシーの変更</h2>
<p>本ポリシーの内容は、法令の変更や運営上の必要に応じて、予告なく変更することがあります。</p>

<h2>10. プライバシーポリシーの言語</h2>
<p>本ポリシーは日本語で作成しており、日本語のポリシーを正文とします。ほかの言語のポリシーは参考のための翻訳です。日本語のポリシーと翻訳の内容に違いがある場合は、日本語のポリシーが優先します。</p>

<h2>11. お問い合わせ</h2>
<p>本ポリシーに関するお問い合わせは、<a href="./contact.html">お問い合わせページ</a>で案内している連絡先（GitHub Issues）よりお願いいたします。なお、GitHub Issues に投稿された内容は公開され、GitHub社のプライバシーポリシーに従って取り扱われます。</p>

<p class="enacted-date">制定日：2026年7月11日<br>改定日：2026年12月12日</p>
"""],
    'contact.html': ['お問い合わせ', '本サイト「Games」へのお問い合わせ方法のご案内です。不具合報告やご意見はGitHub Issuesで受け付けています。', """
<p>
アプリの不具合報告、ご意見・ご感想、掲載内容に関するお問い合わせなどは、下記の連絡先までお寄せください。内容を確認の上、必要に応じてご返信いたします。
</p>

<div class="contact-box">
<h2>GitHub Issues（不具合報告・ご要望）</h2>
<p>GitHubアカウントをお持ちの方は、Issues から投稿していただけます。受付先はアプリごとに分かれています。該当するアプリの Issues からお寄せください（サイト全体についてはどちらからでも構いません）。</p>
<p><a href="https://github.com/happytaro0103/blackjack/issues" target="_blank" rel="noopener noreferrer">ブラックジャックの Issues を開く</a></p>
<p><a href="https://github.com/happytaro0103/baccarat/issues" target="_blank" rel="noopener noreferrer">バカラの Issues を開く</a></p>
<p><a href="https://github.com/happytaro0103/poker/issues" target="_blank" rel="noopener noreferrer">ポーカーの Issues を開く</a></p>
</div>

<div class="contact-box">
<h2>運営者</h2>
<p>運営者：happytaro0103<br>
<a href="https://github.com/happytaro0103" target="_blank" rel="noopener noreferrer">GitHub プロフィール</a></p>
</div>

<p class="note">
※ Issues に投稿された内容は公開されます。個人情報（氏名・メールアドレス・電話番号など）は書き込まないようご注意ください。<br>
※ お問い合わせへの返信には、お時間をいただく場合があります。
</p>
"""],
  },
  'en': {
    'privacy-policy.html': ['Privacy Policy', 'Privacy policy for the Games site, covering cookies, advertising, analytics and saved learning data.', """
<p>Games (the trainers and articles published on this site; "this site") respects your privacy and works to protect personal and usage information appropriately.</p>

<h2>1. Information collected</h2>
<p>When you visit this site, information such as your IP address, browser information and cookies may be collected automatically by advertising providers and similar services.</p>
<p>This site has no input forms and does not directly collect personal information such as your name or email address.</p>

<h2>2. How information is used</h2>
<p>Collected information is used to operate and improve this site, fix problems, analyze usage and optimize advertising.</p>

<h2>3. Cookies</h2>
<p>This site may use cookies for convenience, to understand usage and to serve ads. Cookies do not directly collect information that identifies you, such as your name, address, email address or phone number.</p>
<p>You can disable cookies in your browser settings, but some features may become harder to use.</p>

<h2>4. How your training data is stored</h2>
<p>Each trainer's stats, review list and settings are stored only on your device (in the browser's local storage) and are never sent to this site's or any third party's servers. You can delete this data with the delete-records and "Restore default settings" options in each trainer's settings, or by clearing this site's data in your browser.</p>
<p>To let the site work offline, a Service Worker temporarily stores page and design files on your device.</p>

<h2>5. Advertising</h2>
<p>This site uses, or may use in the future, a third-party advertising service (Google AdSense).</p>
<p>Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this site or other websites.</p>
<p>Google's use of advertising cookies enables it and its partners to serve ads based on your visits to this site and/or other sites on the Internet.</p>
<p>You may opt out of personalized advertising by visiting <a href="https://adssettings.google.com/" target="_blank" rel="noopener noreferrer">Google Ads Settings</a>. You can also opt out of third-party vendors' cookies for personalized advertising at <a href="https://www.aboutads.info/" target="_blank" rel="noopener noreferrer">aboutads.info</a>.</p>
<p>Users in the European Economic Area, the United Kingdom and Switzerland are asked for consent before cookies are used for advertising, where required by law.</p>
<p>For how Google uses cookies in advertising, see <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener noreferrer">Google's advertising policies</a>.</p>

<h2>6. Analytics</h2>
<p>This site may use analytics tools. These tools may use cookies to collect traffic data.</p>

<h2>7. Disclaimer</h2>
<p>For our disclaimer, please see the <a href="./terms.html" data-tab="0">Terms of Use</a>.</p>

<h2>8. External links</h2>
<p>This site may contain links to external sites. We are not responsible for the information or services provided on linked sites.</p>

<h2>9. Changes to this policy</h2>
<p>This policy may be changed without notice due to changes in law or operational needs.</p>

<h2>10. Language of this policy</h2>
<p>This policy is written in Japanese, and the Japanese version is the official text. Versions in other languages, including this one, are translations for reference only. If there is any difference between the Japanese version and a translation, the Japanese version prevails.</p>

<h2>11. Contact</h2>
<p>For questions about this policy, please use the contact method (GitHub Issues) listed on the <a href="./contact.html">contact page</a>. Posts on GitHub Issues are public and are handled under GitHub's privacy policy.</p>

<p class="enacted-date">Established: July 11, 2026<br>Last updated: December 12, 2026</p>
"""],
    'contact.html': ['Contact', 'How to contact the Games site. Bug reports and feedback are welcome on GitHub Issues.', """
<p>
For bug reports, feedback, or questions about the content, please use the contact options below. We will review your message and reply if needed.
</p>

<div class="contact-box">
<h2>GitHub Issues (bug reports and requests)</h2>
<p>If you have a GitHub account, you can post on Issues. Each app has its own Issues page; please post on the one for the app concerned (for the site as a whole, either is fine).</p>
<p><a href="https://github.com/happytaro0103/blackjack/issues" target="_blank" rel="noopener noreferrer">Open Issues for Blackjack</a></p>
<p><a href="https://github.com/happytaro0103/baccarat/issues" target="_blank" rel="noopener noreferrer">Open Issues for Baccarat</a></p>
<p><a href="https://github.com/happytaro0103/poker/issues" target="_blank" rel="noopener noreferrer">Open Issues for Poker</a></p>
</div>

<div class="contact-box">
<h2>Operator</h2>
<p>Operator: happytaro0103<br>
<a href="https://github.com/happytaro0103" target="_blank" rel="noopener noreferrer">GitHub profile</a></p>
</div>

<p class="note">
* Posts on Issues are public. Please do not include personal information (name, email address, phone number, etc.).<br>
* Replies may take some time.
</p>
"""],
  },
  'es': {
    'privacy-policy.html': ['Política de privacidad', 'Política de privacidad del sitio Games: cookies, publicidad, analítica y datos de aprendizaje guardados.', """
<p>Games (los entrenadores y artículos publicados en este sitio; «este sitio») respeta tu privacidad y procura proteger adecuadamente la información personal y de uso.</p>

<h2>1. Información recopilada</h2>
<p>Cuando visitas este sitio, información como tu dirección IP, datos del navegador y cookies puede ser recopilada automáticamente por proveedores de publicidad y servicios similares.</p>
<p>Este sitio no tiene formularios y no recopila directamente información personal como tu nombre o tu dirección de correo electrónico.</p>

<h2>2. Uso de la información</h2>
<p>La información recopilada se usa para operar y mejorar este sitio, corregir problemas, analizar el uso y optimizar la publicidad.</p>

<h2>3. Cookies</h2>
<p>Este sitio puede usar cookies por comodidad, para entender el uso y para mostrar anuncios. Las cookies no recopilan directamente información que te identifique, como tu nombre, dirección, correo electrónico o teléfono.</p>
<p>Puedes desactivar las cookies en la configuración de tu navegador, pero algunas funciones pueden volverse más difíciles de usar.</p>

<h2>4. Cómo se guardan tus datos de entrenamiento</h2>
<p>Las estadísticas, la lista de repaso y los ajustes de cada entrenador se guardan solo en tu dispositivo (en el almacenamiento local del navegador) y nunca se envían a los servidores de este sitio ni de terceros. Puedes borrar estos datos con las opciones de borrar el registro y «Restablecer los ajustes» en los ajustes de cada entrenador, o borrando los datos de este sitio en tu navegador.</p>
<p>Para que el sitio funcione sin conexión, un Service Worker guarda temporalmente archivos de páginas y de diseño en tu dispositivo.</p>

<h2>5. Publicidad</h2>
<p>Este sitio usa, o puede usar en el futuro, un servicio de publicidad de terceros (Google AdSense).</p>
<p>Los proveedores externos, incluido Google, usan cookies para mostrar anuncios basados en tus visitas anteriores a este sitio o a otros sitios web.</p>
<p>El uso de cookies publicitarias por parte de Google le permite a él y a sus socios mostrar anuncios basados en tus visitas a este sitio y/o a otros sitios de Internet.</p>
<p>Puedes desactivar la publicidad personalizada en la <a href="https://adssettings.google.com/" target="_blank" rel="noopener noreferrer">configuración de anuncios de Google</a>. También puedes desactivar las cookies de proveedores externos para publicidad personalizada en <a href="https://www.aboutads.info/" target="_blank" rel="noopener noreferrer">aboutads.info</a>.</p>
<p>A los usuarios del Espacio Económico Europeo, el Reino Unido y Suiza se les pide su consentimiento antes de usar cookies para publicidad, cuando la ley lo exige.</p>
<p>Para saber cómo usa Google las cookies en publicidad, consulta las <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener noreferrer">políticas de publicidad de Google</a>.</p>

<h2>6. Analítica</h2>
<p>Este sitio puede usar herramientas de analítica. Estas herramientas pueden usar cookies para recopilar datos de tráfico.</p>

<h2>7. Descargo de responsabilidad</h2>
<p>Consulta el descargo de responsabilidad en los <a href="./terms.html" data-tab="0">Términos de uso</a>.</p>

<h2>8. Enlaces externos</h2>
<p>Este sitio puede contener enlaces a sitios externos. No somos responsables de la información ni de los servicios que ofrezcan.</p>

<h2>9. Cambios en esta política</h2>
<p>Esta política puede cambiar sin previo aviso por cambios en la ley o por necesidades de funcionamiento.</p>

<h2>10. Idioma de esta política</h2>
<p>Esta política está redactada en japonés, y la versión en japonés es el texto oficial. Las versiones en otros idiomas, incluida esta, son traducciones solo de referencia. Si hay alguna diferencia entre la versión en japonés y una traducción, prevalece la versión en japonés.</p>

<h2>11. Contacto</h2>
<p>Para preguntas sobre esta política, usa el medio de contacto (GitHub Issues) indicado en la <a href="./contact.html">página de contacto</a>. Las publicaciones en GitHub Issues son públicas y se gestionan según la política de privacidad de GitHub.</p>

<p class="enacted-date">Establecida: 11 de julio de 2026<br>Última actualización: 12 de diciembre de 2026</p>
"""],
    'contact.html': ['Contacto', 'Cómo contactar con el sitio Games. Los informes de errores y comentarios son bienvenidos en GitHub Issues.', """
<p>Para informar de errores, enviar comentarios o hacer preguntas sobre el contenido, usa las opciones de contacto de abajo. Revisaremos tu mensaje y responderemos si es necesario.</p>

<div class="contact-box">
<h2>GitHub Issues (errores y sugerencias)</h2>
<p>Si tienes una cuenta de GitHub, puedes publicar en Issues. Cada aplicación tiene su propia página de Issues; publica en la de la aplicación correspondiente (para el sitio en general, cualquiera de las dos sirve).</p>
<p><a href="https://github.com/happytaro0103/blackjack/issues" target="_blank" rel="noopener noreferrer">Abrir Issues de Blackjack</a></p>
<p><a href="https://github.com/happytaro0103/baccarat/issues" target="_blank" rel="noopener noreferrer">Abrir Issues de Baccarat</a></p>
<p><a href="https://github.com/happytaro0103/poker/issues" target="_blank" rel="noopener noreferrer">Abrir Issues de Póker</a></p>
</div>

<div class="contact-box">
<h2>Responsable</h2>
<p>Responsable: happytaro0103<br>
<a href="https://github.com/happytaro0103" target="_blank" rel="noopener noreferrer">Perfil de GitHub</a></p>
</div>

<p class="note">* Las publicaciones en Issues son públicas. No incluyas información personal (nombre, correo electrónico, teléfono, etc.).<br>
* Las respuestas pueden tardar un tiempo.</p>
"""],
  },
  'zh-Hant': {
    'privacy-policy.html': ['隱私權政策', '本網站「Games」的隱私權政策，說明Cookie、廣告、流量分析與學習資料的儲存。', """
<p>Games（本網站公開的訓練器與文章，以下稱「本網站」）尊重使用者的隱私，並致力於妥善保護個人資料與使用資訊。</p>

<h2>1. 取得的資訊</h2>
<p>造訪本網站時，廣告服務商等可能會自動取得IP位址、瀏覽器資訊、Cookie等資訊。</p>
<p>本網站沒有輸入表單，不會直接取得姓名、電子郵件地址等個人資料。</p>

<h2>2. 使用目的</h2>
<p>取得的資訊用於本網站的營運、改善、問題處理、使用狀況分析與廣告投放最佳化。</p>

<h2>3. Cookie的使用</h2>
<p>本網站可能為了提升便利性、了解使用狀況與投放廣告而使用Cookie。Cookie不會直接取得姓名、地址、電子郵件地址、電話號碼等可識別個人的資訊。</p>
<p>使用者可以在瀏覽器設定中停用Cookie，但部分功能可能會變得不易使用。</p>

<h2>4. 學習資料的儲存</h2>
<p>各訓練器的成績、複習清單與設定只會儲存在使用者的裝置中（瀏覽器的本機儲存空間），不會傳送到本網站或第三方的伺服器。可以透過各訓練器設定畫面中的刪除學習紀錄、「恢復預設設定」，或刪除瀏覽器的網站資料來清除這些資料。</p>
<p>此外，為了能在離線時使用，Service Worker會將頁面與設計檔案暫時儲存在裝置中。</p>

<h2>5. 廣告</h2>
<p>本網站使用或日後可能使用第三方廣告服務（Google AdSense）。</p>
<p>包括Google在內的第三方廠商會使用Cookie，依據使用者過去造訪本網站或其他網站的紀錄投放廣告。</p>
<p>Google使用廣告Cookie，讓Google及其合作夥伴能依據使用者造訪本網站及／或網路上其他網站的情形投放廣告。</p>
<p>使用者可以前往<a href="https://adssettings.google.com/" target="_blank" rel="noopener noreferrer">Google廣告設定</a>停用個人化廣告，也可以前往<a href="https://www.aboutads.info/" target="_blank" rel="noopener noreferrer">aboutads.info</a>停用第三方廠商用於個人化廣告的Cookie。</p>
<p>對於歐洲經濟區（EEA）、英國與瑞士的使用者，在法律要求的情況下，會在使用廣告Cookie前徵求同意。</p>
<p>關於Google在廣告中如何使用Cookie，請參閱<a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener noreferrer">Google的廣告政策</a>。</p>

<h2>6. 流量分析</h2>
<p>本網站可能使用流量分析工具。這些工具可能會使用Cookie收集流量資料。</p>

<h2>7. 免責事項</h2>
<p>免責事項請參閱<a href="./terms.html" data-tab="0">使用條款</a>。</p>

<h2>8. 外部連結</h2>
<p>本網站可能包含外部網站的連結。對於連結網站提供的資訊與服務，本網站不負任何責任。</p>

<h2>9. 隱私權政策的變更</h2>
<p>本政策可能因法令變更或營運需要而變更，恕不另行通知。</p>

<h2>10. 隱私權政策的語言</h2>
<p>本政策以日文撰寫，並以日文版為正式文本。其他語言的版本（包括本頁）僅為參考用的翻譯。日文版與翻譯的內容有差異時，以日文版為準。</p>

<h2>11. 聯絡方式</h2>
<p>關於本政策的問題，請透過<a href="./contact.html">聯絡我們</a>頁面中的聯絡方式（GitHub Issues）聯繫。發佈在GitHub Issues的內容會公開，並依GitHub的隱私權政策處理。</p>

<p class="enacted-date">制定日：2026年7月11日<br>最後更新：2026年12月12日</p>
"""],
    'contact.html': ['聯絡我們', '本網站「Games」的聯絡方式。歡迎透過GitHub Issues回報問題或提供意見。', """
<p>回報程式問題、提供意見或詢問內容相關問題，請使用下列聯絡方式。確認內容後，必要時會回覆。</p>

<div class="contact-box">
<h2>GitHub Issues（問題回報與建議）</h2>
<p>擁有GitHub帳號的使用者可以在Issues發文。每個應用程式有各自的Issues頁面，請在相關應用程式的Issues發文（關於整個網站的問題，在任一個發文都可以）。</p>
<p><a href="https://github.com/happytaro0103/blackjack/issues" target="_blank" rel="noopener noreferrer">開啟21點的Issues</a></p>
<p><a href="https://github.com/happytaro0103/baccarat/issues" target="_blank" rel="noopener noreferrer">開啟百家樂的Issues</a></p>
<p><a href="https://github.com/happytaro0103/poker/issues" target="_blank" rel="noopener noreferrer">開啟撲克的Issues</a></p>
</div>

<div class="contact-box">
<h2>經營者</h2>
<p>經營者：happytaro0103<br>
<a href="https://github.com/happytaro0103" target="_blank" rel="noopener noreferrer">GitHub個人頁面</a></p>
</div>

<p class="note">※ 發佈在Issues的內容會公開，請勿填寫個人資料（姓名、電子郵件地址、電話號碼等）。<br>
※ 回覆可能需要一些時間。</p>
"""],
  },
  'ko': {
    'privacy-policy.html': ['개인정보 처리방침', '이 사이트 ‘Games’의 개인정보 처리방침입니다. 쿠키, 광고, 분석, 학습 데이터 저장에 대해 설명합니다.', """
<p>Games(이 사이트에서 공개하는 트레이너와 글. 이하 「이 사이트」)는 이용자의 개인정보를 존중하며, 개인정보와 이용 정보를 적절히 보호하기 위해 노력합니다.</p>

<h2>1. 수집하는 정보</h2>
<p>이 사이트에 접속하면 IP 주소, 브라우저 정보, 쿠키 등의 정보가 광고 사업자 등에 의해 자동으로 수집될 수 있습니다.</p>
<p>이 사이트에는 입력 양식이 없으며, 이름이나 이메일 주소 같은 개인정보를 이 사이트가 직접 수집하지 않습니다.</p>

<h2>2. 이용 목적</h2>
<p>수집한 정보는 이 사이트의 운영·개선, 문제 대응, 이용 현황 분석, 광고 최적화를 위해 이용합니다.</p>

<h2>3. 쿠키</h2>
<p>이 사이트는 편의성 향상, 이용 현황 파악, 광고 게재를 위해 쿠키를 사용할 수 있습니다. 쿠키는 이름, 주소, 이메일 주소, 전화번호 등 개인을 식별하는 정보를 직접 수집하지 않습니다.</p>
<p>브라우저 설정에서 쿠키를 끌 수 있지만, 일부 기능을 이용하기 어려워질 수 있습니다.</p>

<h2>4. 학습 데이터의 저장</h2>
<p>각 트레이너의 성적, 복습 목록, 설정은 이용자의 기기(브라우저의 로컬 저장소)에만 저장되며, 이 사이트나 제3자의 서버로 전송되지 않습니다. 각 트레이너 설정 화면의 학습 기록 삭제·「설정 초기화」 또는 브라우저에서 이 사이트의 데이터를 삭제하여 지울 수 있습니다.</p>
<p>오프라인에서도 이용할 수 있도록 Service Worker가 페이지와 디자인 파일을 기기에 일시적으로 저장합니다.</p>

<h2>5. 광고</h2>
<p>이 사이트는 제3자 광고 서비스(Google AdSense)를 이용하고 있거나 앞으로 이용할 수 있습니다.</p>
<p>Google을 포함한 제3자 공급업체는 쿠키를 사용하여 이용자가 이 사이트나 다른 웹사이트를 이전에 방문한 기록을 바탕으로 광고를 게재합니다.</p>
<p>Google은 광고 쿠키를 사용함으로써 Google과 파트너가 이 사이트 및 인터넷의 다른 사이트 방문 기록을 바탕으로 광고를 게재할 수 있습니다.</p>
<p><a href="https://adssettings.google.com/" target="_blank" rel="noopener noreferrer">Google 광고 설정</a>에서 맞춤 광고를 해제할 수 있습니다. 또한 <a href="https://www.aboutads.info/" target="_blank" rel="noopener noreferrer">aboutads.info</a>에서 제3자 공급업체의 맞춤 광고용 쿠키를 해제할 수 있습니다.</p>
<p>유럽 경제 지역, 영국, 스위스의 이용자에게는 법률에서 요구하는 경우 광고용 쿠키를 사용하기 전에 동의를 구합니다.</p>
<p>Google이 광고에서 쿠키를 사용하는 방식은 <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener noreferrer">Google 광고 정책</a>을 참고하세요.</p>

<h2>6. 분석 도구</h2>
<p>이 사이트는 분석 도구를 이용할 수 있습니다. 분석 도구는 트래픽 데이터를 수집하기 위해 쿠키를 사용할 수 있습니다.</p>

<h2>7. 면책 사항</h2>
<p>면책 사항은 <a href="./terms.html" data-tab="0">이용약관</a>을 확인해 주세요.</p>

<h2>8. 외부 링크</h2>
<p>이 사이트에는 외부 사이트로 가는 링크가 포함될 수 있습니다. 링크된 사이트에서 제공하는 정보나 서비스에 대해서는 책임을 지지 않습니다.</p>

<h2>9. 방침의 변경</h2>
<p>이 방침은 법령의 변경이나 운영상의 필요에 따라 예고 없이 변경될 수 있습니다.</p>

<h2>10. 방침의 언어</h2>
<p>이 방침은 일본어로 작성되었으며, 일본어 방침을 정본으로 합니다. 다른 언어의 방침(이 페이지 포함)은 참고용 번역입니다. 일본어 방침과 번역의 내용이 다른 경우에는 일본어 방침이 우선합니다.</p>

<h2>11. 문의</h2>
<p>이 방침에 관한 문의는 <a href="./contact.html">문의 페이지</a>에 적힌 방법(GitHub Issues)으로 해 주세요. GitHub Issues에 올린 글은 공개되며, GitHub의 개인정보 처리방침에 따라 처리됩니다.</p>

<p class="enacted-date">제정일: 2026년 7월 11일<br>최종 수정일: 2026년 12월 12일</p>
"""],
    'contact.html': ['문의', '이 사이트 ‘Games’ 문의 방법. 버그 신고와 의견은 GitHub Issues로 보내 주세요.', """
<p>
버그 신고, 의견, 내용에 관한 질문은 아래 방법으로 연락해 주세요. 내용을 확인한 뒤 필요한 경우 답변합니다.
</p>

<div class="contact-box">
<h2>GitHub Issues (버그 신고·요청)</h2>
<p>GitHub 계정이 있으면 Issues에 글을 올릴 수 있습니다. 앱마다 Issues가 따로 있으니, 해당 앱의 Issues에 올려 주세요(사이트 전체에 관한 내용은 어느 쪽이든 괜찮습니다).</p>
<p><a href="https://github.com/happytaro0103/blackjack/issues" target="_blank" rel="noopener noreferrer">블랙잭 Issues 열기</a></p>
<p><a href="https://github.com/happytaro0103/baccarat/issues" target="_blank" rel="noopener noreferrer">바카라 Issues 열기</a></p>
<p><a href="https://github.com/happytaro0103/poker/issues" target="_blank" rel="noopener noreferrer">포커 Issues 열기</a></p>
</div>

<div class="contact-box">
<h2>운영자</h2>
<p>운영자: happytaro0103<br>
<a href="https://github.com/happytaro0103" target="_blank" rel="noopener noreferrer">GitHub 프로필</a></p>
</div>

<p class="note">
※ Issues에 올린 글은 공개됩니다. 개인정보(이름, 이메일 주소, 전화번호 등)는 적지 마세요.<br>
※ 답변까지 시간이 걸릴 수 있습니다.
</p>
"""],
  },
}

# トップページ（親ページ）の文言（5言語。簡体字は繁体字から t2s.py で作る）
# site: サイト名（全言語で Games） / tag: タイトルで名前の後ろに付ける説明（検索結果・タブ用） / desc: 検索用の説明文 / apps: [アプリ名, 一覧の説明] をブラックジャック・バカラ・ポーカーの順 / note: 注意書き（\n の位置で改行してよい）
HOME = {
  'ja': dict(site='Games', tag='テーブルゲームのルールと確率の練習',
    desc='ゲームのルールと確率を、問題を解いて学べる無料のトレーナー集。ブラックジャック（基本戦略）、バカラ（点数の数え方と3枚目のルール）、ポーカー（テキサスホールデムの判断）があり、どれも6言語に対応しています。',
    apps=[['ブラックジャック', 'ヒットやスタンドなど、|どの判断が正しいかを|問題を解いて覚える。|実戦練習・|戦略表・|解説つき'],
          ['バカラ', '点数の数え方と|3枚目のルールを、|問題を解いて覚える。|実戦練習・|解説つき'],
          ['ポーカー', '参加するか降りるかなど、|どの判断がよいかを|問題を解いて覚える。|実戦練習・|ハンド表・|解説つき']],
    about='テーブルゲームのルールと判断を、|問題を解きながら覚える|無料の練習サイトです。|間違えた問題は|復習で何度でも|練習できます。|お金は賭けず、|登録もいりません。',
    note='学習・娯楽目的の情報サイトです。|ギャンブルを勧めるものではありません。'),
  'en': dict(site='Games', tag='Practice Table Game Rules and Odds',
    desc="Free trainers for learning game rules and odds by answering questions: Blackjack (basic strategy), Baccarat (counting points and the third-card rules) and Poker (Texas Hold'em decisions), all in six languages.",
    apps=[['Blackjack', 'Learn the right play — hit, stand and more — by answering questions. With practice play, a strategy chart and guides'],
          ['Baccarat', 'Learn how to count points and the third-card rules by answering questions. With practice play and guides'],
          ['Poker', "Learn when to play or fold in Texas Hold'em by answering questions. With live play, a hand chart and guides"]],
    about='Free practice for table games. Answer questions to learn the right decisions and review your mistakes. No money, no sign-up.',
    note='A site for learning and entertainment. |It does not encourage gambling.'),
  'es': dict(site='Games', tag='Practica las reglas y probabilidades del blackjack, el baccarat y el póquer',
    desc="Entrenadores gratuitos para aprender las reglas y probabilidades de los juegos respondiendo preguntas: Blackjack (estrategia básica), Baccarat (puntos y reglas de la tercera carta) y Póker (decisiones de Texas Hold'em), todos en seis idiomas.",
    apps=[['Blackjack', 'Aprende la jugada correcta —pedir, plantarse y más— respondiendo preguntas. Con práctica de partida, tabla de estrategia y guías'],
          ['Baccarat', 'Aprende a contar los puntos y las reglas de la tercera carta respondiendo preguntas. Con práctica en vivo y guías'],
          ['Póker', "Aprende cuándo jugar o retirarte en Texas Hold'em respondiendo preguntas. Con práctica en vivo, tabla de manos y guías"]],
    about='Práctica gratuita: responde preguntas y repasa tus errores. Sin dinero ni registro.',
    note='Sitio de aprendizaje y entretenimiento. |No fomenta los juegos de azar.'),
  'zh-Hant': dict(site='Games', tag='桌台遊戲規則與機率練習',
    desc='透過解題學習遊戲規則與機率的免費練習工具。提供21點（基本策略）、百家樂（點數算法與第三張牌規則）與撲克（德州撲克的判斷），皆支援6種語言。',
    apps=[['21點', '透過解題，|學會要牌、停牌等|正確的判斷。|附實戰練習、|策略表與解說'],
          ['百家樂', '透過解題，|學會點數的算法與|第三張牌的規則。|附實戰練習與解說'],
          ['撲克', '透過解題，|學會德州撲克中|參與或棄牌等|判斷。|附實戰練習、|起手牌表與解說']],
    about='透過解題，|記住桌台遊戲的|規則與判斷的|免費練習網站。|答錯的題目|可以在複習中|反覆練習。|不需下注金錢，|也不需註冊。',
    note='本站為學習與娛樂目的的資訊網站，|並非鼓勵賭博。'),
  'ko': dict(site='Games', tag='테이블 게임 규칙과 확률 연습',
    desc='문제를 풀면서 게임의 규칙과 확률을 배우는 무료 트레이너 모음입니다. 블랙잭(기본 전략), 바카라(점수 계산법과 세 번째 카드 규칙), 포커(텍사스 홀덤의 판단)가 있으며, 모두 6개 언어를 지원합니다.',
    apps=[['블랙잭', '문제를 풀면서 히트·스탠드 등 올바른 판단을 익힙니다. 실전 연습·전략표·해설 포함'],
          ['바카라', '문제를 풀면서 점수 계산법과 세 번째 카드 규칙을 익힙니다. 실전 연습·해설 포함'],
          ['포커', '문제를 풀면서 텍사스 홀덤에서 참여할지 폴드할지 등의 판단을 익힙니다. 실전 연습·핸드 표·해설 포함']],
    about='문제를 풀면서 테이블 게임의 규칙과 판단을 익히는 무료 연습 사이트입니다. 틀린 문제는 복습에서 몇 번이든 연습할 수 있습니다. 돈을 걸지 않으며 회원 가입도 필요 없습니다.',
    note='학습·오락 목적의 정보 사이트입니다. |도박을 권하지 않습니다.'),
}


# 利用規約（規約・プライバシーのページの1枚目）。tools/build_site.py が C[言語]["terms.html"] に入れる
TERMS = {
  'ja': ['利用規約', '本サイト「Games」の利用規約です。学習・娯楽目的のサイトであること、情報の正確性、学習記録の保存、著作権、損害の責任などについて記載しています。', """
<p>Games（このサイトで公開しているトレーナーと記事。以下「当サイト」）をご利用になる前に、次の内容をご確認ください。当サイトをご利用になった時点で、この規約に同意したものとみなします。</p>

<h2>1. 学習・娯楽を目的としたサイトです</h2>
<p>当サイトは、テーブルゲームのルールと確率を学ぶための、学習・娯楽を目的とした情報サイトです。ギャンブル（賭博）を勧めるものではありません。当サイトで実際のお金を賭けることはできません。</p>

<h2>2. 勝利や利益を保証するものではありません</h2>
<p>当サイトで紹介する戦略や確率は、ゲームの仕組みを理解するためのものです。どのように遊んでも、勝利や利益を保証するものではありません。当サイトの戦略どおりに遊んでも、カジノ側が有利であることに変わりはありません。</p>

<h2>3. 情報の正確性について</h2>
<p>当サイトは、できる限り正確な情報を提供するよう努めていますが、その正確性・完全性・最新性を保証するものではありません。ルールや配当は、カジノや地域によって異なることがあります。</p>

<h2>4. 学習記録の保存について</h2>
<p>トレーナーの学習記録と設定は、お使いの端末のブラウザの中だけに保存され、当サイト運営者のもとには送られません。ブラウザのデータの削除、端末の変更・故障などで消えることがあり、消えた記録は元に戻せません。大切な記録は、設定の「エクスポート」でファイルに控えを取ってください。記録が消えたことについて、当サイト運営者は責任を負いません。</p>

<h2>5. 外部リンク・広告について</h2>
<p>当サイトには、ほかのサイトへのリンクや広告が含まれることがあります。リンク先のサイトや広告の内容、そこで提供される商品・サービスについて、当サイト運営者は責任を負いません。</p>

<h2>6. 著作権について</h2>
<p>当サイトの文章・画像・プログラムなどの著作権は、当サイト運営者または正当な権利を持つ者に帰属します。法律で認められた範囲を超えて、無断で転載・複製・改変することを禁止します。</p>

<h2>7. 損害について</h2>
<p>当サイトの利用、または当サイトの情報をもとに行ったギャンブル等の結果（金銭的な損失を含む）について、当サイト運営者は一切の責任を負いません。</p>

<h2>8. サイトの変更・停止について</h2>
<p>当サイトの内容やアドレスは、予告なく変更することがあります。また、当サイトの公開を予告なく中断・終了することがあります。これらによって生じた不利益について、当サイト運営者は責任を負いません。</p>

<h2>9. 法令の遵守について</h2>
<p>賭博に関する法律は、国や地域によって異なります。お住まいの国や地域の法令に従ってください。日本国内では、法律で認められたものを除き、賭博は禁止されています。</p>

<h2>10. のめり込みについて</h2>
<p>ギャンブルにのめり込んでいると感じたら、ひとりで抱え込まず、家族や専門の相談窓口に相談してください。日本では、お住まいの都道府県・政令指定都市の精神保健福祉センターなどで相談できます。</p>

<h2>11. 本規約の変更</h2>
<p>本規約の内容は、必要に応じて予告なく変更することがあります。変更後の規約は、このページに掲載した時点から効力を持ちます。変更したときは、このページの日付を更新します。</p>

<h2>12. 準拠法・裁判管轄</h2>
<p>本規約は、日本の法律に従って解釈されます。当サイトに関して争いが生じた場合は、東京地方裁判所を第一審の専属的合意管轄裁判所とします。</p>

<h2>13. 規約の言語</h2>
<p>本規約は日本語で作成しており、日本語の規約を正文とします。ほかの言語の規約は参考のための翻訳です。日本語の規約と翻訳の内容に違いがある場合は、日本語の規約が優先します。</p>

<p class="enacted-date">制定日：2026年12月4日<br>改定日：2026年12月12日</p>
"""],
  'en': ['Terms of Use', 'Terms of use for the Games site: a site for learning and entertainment, accuracy of information, saving learning records, copyright, responsibility for damages and more.', """
<p>Please read the following before using Games (the trainers and articles published on this site; "this site"). By using this site, you agree to these terms.</p>

<h2>1. A site for learning and entertainment</h2>
<p>This site is an information site for learning the rules and probabilities of table games, for learning and entertainment. It does not encourage gambling. You cannot bet real money on this site.</p>

<h2>2. No guarantee of winning or profit</h2>
<p>The strategies and probabilities on this site are meant to help you understand how the games work. No way of playing guarantees winning or profit. Even if you play by the strategies on this site, the casino still has the edge.</p>

<h2>3. Accuracy of information</h2>
<p>We try to provide accurate information, but we do not guarantee that it is accurate, complete or up to date. Rules and payouts may differ between casinos and regions.</p>

<h2>4. Saving your learning records</h2>
<p>The trainers' learning records and settings are saved only in the browser on your device and are not sent to the operator of this site. They may be lost if you clear your browser data, change devices or your device breaks, and lost records cannot be restored. To keep a copy of important records, use "Export" in Settings to save them to a file. The operator of this site accepts no responsibility for lost records.</p>

<h2>5. External links and ads</h2>
<p>This site may contain links to other sites and advertisements. The operator of this site accepts no responsibility for the content of linked sites or ads, or for the products and services offered there.</p>

<h2>6. Copyright</h2>
<p>The copyright in the text, images, programs and other content of this site belongs to the operator of this site or other rightful owners. Reproducing, copying or modifying them without permission, beyond what the law allows, is prohibited.</p>

<h2>7. Damages</h2>
<p>The operator of this site accepts no responsibility for the use of this site or for the results of gambling or other activities based on its information (including financial losses).</p>

<h2>8. Changes to or suspension of this site</h2>
<p>The content and addresses of this site may change without notice. This site may also be suspended or closed without notice. The operator of this site accepts no responsibility for any disadvantage caused by this.</p>

<h2>9. Following the law</h2>
<p>Gambling laws differ by country and region. Please follow the laws where you live. In Japan, gambling is prohibited except where permitted by law.</p>

<h2>10. If gambling becomes a problem</h2>
<p>If you feel that gambling is getting out of control, don't keep it to yourself. Talk to your family or a professional support service, such as a public support service where you live.</p>

<h2>11. Changes to these terms</h2>
<p>We may change these terms without notice when necessary. Changed terms take effect when they are posted on this page. When we change them, we update the date on this page.</p>

<h2>12. Governing law and jurisdiction</h2>
<p>These terms are governed by the laws of Japan. Any dispute relating to this site shall be subject to the exclusive jurisdiction of the Tokyo District Court as the court of first instance.</p>

<h2>13. Language of these terms</h2>
<p>These terms are written in Japanese, and the Japanese version is the official text. Versions in other languages, including this one, are translations for reference only. If there is any difference between the Japanese version and a translation, the Japanese version prevails.</p>

<p class="enacted-date">Established: December 4, 2026<br>Last updated: December 12, 2026</p>
"""],
  'es': ['Términos de uso', 'Términos de uso del sitio Games: un sitio para aprender y entretenerse, exactitud de la información, cómo se guarda el registro de aprendizaje, derechos de autor, responsabilidad por daños y más.', """
<p>Antes de usar Games (los entrenadores y artículos publicados en este sitio; «este sitio»), lee lo siguiente. Al usar este sitio, aceptas estos términos.</p>

<h2>1. Un sitio para aprender y entretenerse</h2>
<p>Este sitio es un sitio informativo para aprender las reglas y probabilidades de los juegos de mesa, con fines de aprendizaje y entretenimiento. No fomenta los juegos de apuestas. En este sitio no se puede apostar dinero real.</p>

<h2>2. No garantizamos ganancias</h2>
<p>Las estrategias y probabilidades de este sitio sirven para entender cómo funcionan los juegos. Ninguna forma de jugar garantiza ganar ni obtener beneficios. Aunque juegues con las estrategias de este sitio, la ventaja sigue siendo del casino.</p>

<h2>3. Exactitud de la información</h2>
<p>Procuramos ofrecer información correcta, pero no garantizamos que sea exacta, completa ni actual. Las reglas y los pagos pueden variar según el casino y la región.</p>

<h2>4. Cómo se guarda el registro de aprendizaje</h2>
<p>El registro de aprendizaje y los ajustes de los entrenadores se guardan solo en el navegador de tu dispositivo y no se envían al responsable de este sitio. Pueden perderse si borras los datos del navegador, cambias de dispositivo o este se estropea, y lo perdido no se puede recuperar. Para guardar una copia de un registro importante, usa «Exportar» en Ajustes. El responsable de este sitio no acepta ninguna responsabilidad por la pérdida de registros.</p>

<h2>5. Enlaces externos y anuncios</h2>
<p>Este sitio puede contener enlaces a otros sitios y anuncios. El responsable de este sitio no acepta ninguna responsabilidad por el contenido de los sitios enlazados ni de los anuncios, ni por los productos y servicios que se ofrezcan en ellos.</p>

<h2>6. Derechos de autor</h2>
<p>Los derechos de autor de los textos, imágenes, programas y demás contenidos de este sitio pertenecen a su responsable o a sus legítimos titulares. Se prohíbe reproducirlos, copiarlos o modificarlos sin permiso, más allá de lo que permita la ley.</p>

<h2>7. Daños</h2>
<p>El responsable de este sitio no acepta ninguna responsabilidad por el uso de este sitio ni por los resultados de apuestas u otras actividades basadas en su información (incluidas las pérdidas económicas).</p>

<h2>8. Cambios o suspensión del sitio</h2>
<p>El contenido y las direcciones de este sitio pueden cambiar sin previo aviso. El sitio también puede suspenderse o cerrarse sin previo aviso. El responsable de este sitio no acepta ninguna responsabilidad por los perjuicios que esto cause.</p>

<h2>9. Cumplimiento de la ley</h2>
<p>Las leyes sobre los juegos de apuestas varían según el país y la región. Cumple las leyes del lugar donde vives. En Japón, los juegos de apuestas están prohibidos salvo en los casos permitidos por la ley.</p>

<h2>10. Si el juego se convierte en un problema</h2>
<p>Si sientes que el juego se te va de las manos, no lo guardes para ti: habla con tu familia o con un servicio de ayuda especializado, como un servicio público de ayuda de tu zona.</p>

<h2>11. Cambios en estos términos</h2>
<p>Podemos cambiar estos términos sin previo aviso cuando sea necesario. Los términos modificados entran en vigor cuando se publican en esta página. Cuando los cambiemos, actualizaremos la fecha de esta página.</p>

<h2>12. Ley aplicable y jurisdicción</h2>
<p>Estos términos se rigen por las leyes de Japón. Cualquier controversia relacionada con este sitio se someterá a la jurisdicción exclusiva del Tribunal de Distrito de Tokio como tribunal de primera instancia.</p>

<h2>13. Idioma de estos términos</h2>
<p>Estos términos están redactados en japonés, y la versión en japonés es el texto oficial. Las versiones en otros idiomas, incluida esta, son traducciones solo de referencia. Si hay alguna diferencia entre la versión en japonés y una traducción, prevalece la versión en japonés.</p>

<p class="enacted-date">Establecidos: 4 de diciembre de 2026<br>Última actualización: 12 de diciembre de 2026</p>
"""],
  'zh-Hant': ['使用條款', '本網站「Games」的使用條款，說明本網站以學習與娛樂為目的、資訊的正確性、學習紀錄的儲存、著作權與損害的責任等。', """
<p>使用Games（本網站公開的訓練器與文章，以下稱「本網站」）之前，請先確認以下內容。使用本網站即表示您同意本條款。</p>

<h2>1. 本網站以學習與娛樂為目的</h2>
<p>本網站是學習桌台遊戲規則與機率、以學習與娛樂為目的的資訊網站，並不鼓勵賭博。本網站無法以真實金錢下注。</p>

<h2>2. 不保證獲勝或獲利</h2>
<p>本網站介紹的策略與機率，是為了理解遊戲的運作方式。無論怎麼玩，都不保證獲勝或獲利。即使依照本網站的策略遊玩，賭場仍然具有優勢。</p>

<h2>3. 關於資訊的正確性</h2>
<p>本網站盡力提供正確的資訊，但不保證其正確性、完整性與即時性。規則與賠率可能因賭場或地區而異。</p>

<h2>4. 關於學習紀錄的儲存</h2>
<p>訓練器的學習紀錄與設定只儲存在您裝置的瀏覽器中，不會傳送給本網站經營者。清除瀏覽器資料、更換裝置或裝置故障時，紀錄可能會消失，消失的紀錄無法復原。重要的紀錄，請用設定中的「匯出」存成檔案備份。對於紀錄的消失，本網站經營者概不負責。</p>

<h2>5. 關於外部連結與廣告</h2>
<p>本網站可能包含其他網站的連結與廣告。對於連結網站與廣告的內容，以及其中提供的商品與服務，本網站經營者概不負責。</p>

<h2>6. 關於著作權</h2>
<p>本網站的文章、圖片、程式等的著作權，屬於本網站經營者或其他合法權利人。禁止在法律允許的範圍之外，未經許可轉載、複製或修改。</p>

<h2>7. 關於損害</h2>
<p>對於使用本網站，或依據本網站資訊進行賭博等行為的結果（包括金錢上的損失），本網站經營者概不負責。</p>

<h2>8. 關於網站的變更與停止</h2>
<p>本網站的內容與網址可能會變更，恕不另行通知。本網站也可能暫停或結束公開，恕不另行通知。對於因此產生的不利，本網站經營者概不負責。</p>

<h2>9. 關於遵守法令</h2>
<p>有關賭博的法律因國家與地區而異。請遵守您所在國家或地區的法令。在日本，除法律允許者外，賭博是被禁止的。</p>

<h2>10. 關於沉迷</h2>
<p>如果您覺得自己沉迷於賭博，請不要獨自承受，向家人或專業的諮詢機構求助，例如您所在地區的公共諮詢窗口。</p>

<h2>11. 本條款的變更</h2>
<p>本條款的內容可能視需要變更，恕不另行通知。變更後的條款自刊登於本頁面時起生效。變更時，會更新本頁面的日期。</p>

<h2>12. 準據法與管轄法院</h2>
<p>本條款依照日本法律解釋。與本網站有關的爭議，以東京地方法院為第一審的專屬合意管轄法院。</p>

<h2>13. 條款的語言</h2>
<p>本條款以日文撰寫，並以日文版為正式文本。其他語言的版本（包括本頁）僅為參考用的翻譯。日文版與翻譯的內容有差異時，以日文版為準。</p>

<p class="enacted-date">制定日：2026年12月4日<br>最後更新：2026年12月12日</p>
"""],
  'ko': ['이용약관', '이 사이트 ‘Games’의 이용약관입니다. 학습·오락 목적의 사이트라는 점, 정보의 정확성, 학습 기록의 저장, 저작권, 손해에 대한 책임 등에 대해 설명합니다.', """
<p>Games(이 사이트에서 공개하는 트레이너와 글. 이하 「이 사이트」)를 이용하기 전에 다음 내용을 확인해 주세요. 이 사이트를 이용하면 이 약관에 동의한 것으로 간주합니다.</p>

<h2>1. 학습·오락을 위한 사이트입니다</h2>
<p>이 사이트는 테이블 게임의 규칙과 확률을 배우기 위한, 학습·오락 목적의 정보 사이트입니다. 도박을 권장하지 않습니다. 이 사이트에서는 실제 돈을 걸 수 없습니다.</p>

<h2>2. 승리나 이익을 보장하지 않습니다</h2>
<p>이 사이트에서 소개하는 전략과 확률은 게임의 구조를 이해하기 위한 것입니다. 어떻게 플레이하더라도 승리나 이익을 보장하지 않습니다. 이 사이트의 전략대로 플레이하더라도 카지노가 유리하다는 점은 변하지 않습니다.</p>

<h2>3. 정보의 정확성</h2>
<p>이 사이트는 가능한 한 정확한 정보를 제공하도록 노력하지만, 정확성·완전성·최신성을 보장하지는 않습니다. 규칙과 배당은 카지노나 지역에 따라 다를 수 있습니다.</p>

<h2>4. 학습 기록의 저장</h2>
<p>트레이너의 학습 기록과 설정은 사용 중인 기기의 브라우저 안에만 저장되며, 이 사이트의 운영자에게 전송되지 않습니다. 브라우저 데이터 삭제, 기기 변경·고장 등으로 사라질 수 있으며, 사라진 기록은 복구할 수 없습니다. 중요한 기록은 설정의 「내보내기」로 파일에 사본을 저장해 두세요. 기록이 사라진 것에 대해 이 사이트의 운영자는 책임을 지지 않습니다.</p>

<h2>5. 외부 링크·광고</h2>
<p>이 사이트에는 다른 사이트로의 링크나 광고가 포함될 수 있습니다. 링크된 사이트나 광고의 내용, 그곳에서 제공되는 상품·서비스에 대해 이 사이트의 운영자는 책임을 지지 않습니다.</p>

<h2>6. 저작권</h2>
<p>이 사이트의 글·이미지·프로그램 등의 저작권은 이 사이트의 운영자 또는 정당한 권리를 가진 자에게 있습니다. 법률로 허용된 범위를 넘어 무단으로 전재·복제·변경하는 것을 금지합니다.</p>

<h2>7. 손해</h2>
<p>이 사이트의 이용 또는 이 사이트의 정보를 바탕으로 한 도박 등의 결과(금전적 손실 포함)에 대해 이 사이트의 운영자는 일절 책임을 지지 않습니다.</p>

<h2>8. 사이트의 변경·중지</h2>
<p>이 사이트의 내용과 주소는 예고 없이 변경될 수 있습니다. 또한 이 사이트의 공개를 예고 없이 중단·종료할 수 있습니다. 이로 인해 생긴 불이익에 대해 이 사이트의 운영자는 책임을 지지 않습니다.</p>

<h2>9. 법령 준수</h2>
<p>도박에 관한 법률은 나라와 지역에 따라 다릅니다. 거주하는 나라나 지역의 법령을 따라 주세요. 일본에서는 법률로 허용된 것을 제외하고 도박이 금지되어 있습니다.</p>

<h2>10. 도박에 빠졌다고 느껴질 때</h2>
<p>도박에 빠져 있다고 느껴지면 혼자 고민하지 말고 가족이나 전문 상담 기관(거주 지역의 공공 상담 창구 등)에 상담해 주세요.</p>

<h2>11. 약관의 변경</h2>
<p>이 약관의 내용은 필요에 따라 예고 없이 변경될 수 있습니다. 변경된 약관은 이 페이지에 게시한 시점부터 효력을 가집니다. 변경할 때는 이 페이지의 날짜를 갱신합니다.</p>

<h2>12. 준거법·관할 법원</h2>
<p>이 약관은 일본 법률에 따라 해석됩니다. 이 사이트와 관련하여 분쟁이 생긴 경우에는 도쿄 지방법원을 제1심의 전속적 합의 관할 법원으로 합니다.</p>

<h2>13. 약관의 언어</h2>
<p>이 약관은 일본어로 작성되었으며, 일본어 약관을 정본으로 합니다. 다른 언어의 약관(이 페이지 포함)은 참고용 번역입니다. 일본어 약관과 번역의 내용이 다른 경우에는 일본어 약관이 우선합니다.</p>

<p class="enacted-date">제정일: 2026년 12월 4일<br>최종 수정일: 2026년 12월 12일</p>
"""],
}


# 「このサイトについて」のページ（about.html）: [題名, 検索用の説明文, 本文]。
# 1 はゲーム名を出さない言い方。2 はゲームごとに確かめ方が違うのでゲーム名を書く（ゲームが増えたら1行足す）。
# 広告の審査で目に付きやすいので「カジノ」の言葉は使わない
ABOUT = {
  'ja': ['このサイトについて', '本サイト「Games」の目的、内容の確かめ方、作り方、ギャンブルについての考え方、運営者をまとめています。', """
<h2>どんなサイトか</h2>
<p>Games（ゲームズ）は、テーブルゲームのルールと判断を、問題を解きながら覚える無料の練習サイトです。間違えた問題は、復習で何度でも練習できます。お金は賭けず、登録もいりません。どのアプリも6つの言語で使えます。</p>

<h2>内容の確かめ方</h2>
<ul>
<li><strong>ブラックジャック</strong>：トレーナーの答え（基本戦略）は、広く公表されている基本戦略の表と、すべてのマスを1つずつ照らし合わせる試験で確かめています。ハウスエッジなどの数字は、数千万回の勝負を計算機で試して求めています。</li>
<li><strong>バカラ</strong>：点数の数え方と3枚目のルールは、実際の台で使われている決まりをもとにしています。</li>
<li><strong>ポーカー</strong>：席ごとの参加する手の表は、一般に使われている考え方をもとに作っています。</li>
<li><strong>ルールやマナーの記事</strong>：複数の資料で確かめてから書いています。決まりは国や店によって違うので、記事に書いたのは一般的な例です。</li>
</ul>

<h2>作り方</h2>
<p>このサイトのアプリと記事は、運営者が AI（Claude）の手を借りて作っています。内容は運営者が確かめてから公開しています。誤りを見つけたときは、<a href="./contact.html">お問い合わせ</a>から知らせていただけるとありがたいです。</p>

<h2>ギャンブルについて</h2>
<p>このサイトは、ゲームのしくみを学ぶためのものです。勝つ方法を教えるものではなく、お金を賭けて遊ぶことを勧めるものでもありません。これらのゲームは、どう遊んでも、長く続けるほど平均して負けるしくみです。賭け事についての決まりは国や地域によって違うので、お住まいの地域の法令に従ってください。</p>

<h2>運営者</h2>
<p>運営者：happytaro0103<br>
<a href="https://github.com/happytaro0103" target="_blank" rel="noopener noreferrer">GitHub プロフィール</a></p>
<p>ご意見や不具合の報告は、<a href="./contact.html">お問い合わせ</a>のページからお寄せください。</p>
"""],
  'en': ['About this site', 'About the Games site: its purpose, how we check the content, how it is made, our view on gambling, and who runs it.', """
<h2>What this site is</h2>
<p>Games is a free practice site for learning the rules and decisions of table games by answering questions. You can practice the questions you missed as many times as you like. No money is involved and no sign-up is needed. Every app is available in six languages.</p>

<h2>How we check the content</h2>
<ul>
<li><strong>Blackjack</strong>: The trainer's answers (basic strategy) are checked by a test that compares every cell with widely published basic strategy charts. Figures such as the house edge come from computer simulations of tens of millions of hands.</li>
<li><strong>Baccarat</strong>: The point counting and third-card rules follow the rules used at real tables.</li>
<li><strong>Poker</strong>: The charts of hands to play from each seat are based on commonly used approaches.</li>
<li><strong>Articles on rules and etiquette</strong>: We check several sources before writing. Rules differ by country and venue, so the articles describe common examples.</li>
</ul>

<h2>How it is made</h2>
<p>The apps and articles on this site are made by the operator with the help of AI (Claude). The operator checks the content before publishing. If you find a mistake, please let us know through the <a href="./contact.html">contact page</a>.</p>

<h2>About gambling</h2>
<p>This site is for learning how the games work. It does not teach ways to win, and it does not encourage playing for money. However you play these games, the longer you play, the more you lose on average. Gambling laws differ by country and region, so please follow the laws where you live.</p>

<h2>Operator</h2>
<p>Operator: happytaro0103<br>
<a href="https://github.com/happytaro0103" target="_blank" rel="noopener noreferrer">GitHub profile</a></p>
<p>Please send feedback and bug reports through the <a href="./contact.html">contact page</a>.</p>
"""],
  'es': ['Acerca de este sitio', 'Acerca del sitio Games: su propósito, cómo comprobamos el contenido, cómo se hace, nuestra postura sobre el juego y quién lo gestiona.', """
<h2>Qué es este sitio</h2>
<p>Games es un sitio gratuito para aprender las reglas y las decisiones de los juegos de mesa respondiendo preguntas. Puedes practicar las preguntas que fallaste tantas veces como quieras. No se usa dinero y no hace falta registrarse. Todas las aplicaciones están disponibles en seis idiomas.</p>

<h2>Cómo comprobamos el contenido</h2>
<ul>
<li><strong>Blackjack</strong>: Las respuestas del entrenador (estrategia básica) se comprueban con una prueba que compara cada casilla con las tablas de estrategia básica publicadas. Cifras como la ventaja de la casa se obtienen simulando decenas de millones de manos por ordenador.</li>
<li><strong>Baccarat</strong>: El conteo de puntos y las reglas de la tercera carta siguen las reglas que se usan en las mesas reales.</li>
<li><strong>Póker</strong>: Las tablas de manos para jugar desde cada posición se basan en enfoques de uso común.</li>
<li><strong>Artículos sobre reglas y etiqueta</strong>: Consultamos varias fuentes antes de escribirlos. Las normas varían según el país y el local, por lo que los artículos describen ejemplos habituales.</li>
</ul>

<h2>Cómo se hace</h2>
<p>Las aplicaciones y los artículos de este sitio los hace el responsable con la ayuda de IA (Claude). El responsable revisa el contenido antes de publicarlo. Si encuentras un error, avísanos desde la <a href="./contact.html">página de contacto</a>.</p>

<h2>Sobre el juego con dinero</h2>
<p>Este sitio sirve para aprender cómo funcionan los juegos. No enseña a ganar ni anima a jugar con dinero. Juegues como juegues, cuanto más tiempo juegues, más pierdes de media. Las leyes sobre el juego varían según el país y la región; respeta las leyes del lugar donde vives.</p>

<h2>Responsable</h2>
<p>Responsable: happytaro0103<br>
<a href="https://github.com/happytaro0103" target="_blank" rel="noopener noreferrer">Perfil de GitHub</a></p>
<p>Envía tus comentarios e informes de errores desde la <a href="./contact.html">página de contacto</a>.</p>
"""],
  'zh-Hant': ['關於本站', '介紹本網站「Games」的目的、內容的確認方式、製作方式、對賭博的看法，以及營運者。', """
<h2>這是什麼網站</h2>
<p>Games是透過解題，記住桌台遊戲的規則與判斷的免費練習網站。答錯的題目可以在複習中反覆練習。不需下注金錢，也不需註冊。每個應用程式都支援6種語言。</p>

<h2>內容的確認方式</h2>
<ul>
<li><strong>21點</strong>：訓練器的答案（基本策略）以測試逐格比對廣泛公開的基本策略表來確認。莊家優勢等數字是以電腦模擬數千萬局求得。</li>
<li><strong>百家樂</strong>：點數的算法與第三張牌的規則，依據實際牌桌使用的規則。</li>
<li><strong>撲克</strong>：各座位參與的起手牌表，依據一般常用的思路製作。</li>
<li><strong>規則與禮儀的文章</strong>：參考多個來源確認後撰寫。規則因國家與場所而異，文章中寫的是一般的例子。</li>
</ul>

<h2>製作方式</h2>
<p>本站的應用程式與文章，由營運者藉助AI（Claude）製作。內容經營運者確認後才公開。若發現錯誤，歡迎透過<a href="./contact.html">聯絡我們</a>告知。</p>

<h2>關於賭博</h2>
<p>本站是用來學習遊戲機制的網站。不教授獲勝的方法，也不鼓勵以金錢下注遊玩。這些遊戲無論怎麼玩，玩得越久，平均而言輸得越多。有關賭博的規定因國家與地區而異，請遵守您所在地區的法令。</p>

<h2>營運者</h2>
<p>營運者：happytaro0103<br>
<a href="https://github.com/happytaro0103" target="_blank" rel="noopener noreferrer">GitHub個人頁面</a></p>
<p>意見與問題回報，請透過<a href="./contact.html">聯絡我們</a>頁面提出。</p>
"""],
  'ko': ['사이트 소개', '이 사이트 ‘Games’의 목적, 내용 확인 방법, 만드는 방법, 도박에 대한 생각, 운영자를 소개합니다.', """
<h2>어떤 사이트인가요</h2>
<p>Games(게임즈)는 문제를 풀면서 테이블 게임의 규칙과 판단을 익히는 무료 연습 사이트입니다. 틀린 문제는 복습에서 몇 번이든 연습할 수 있습니다. 돈을 걸지 않으며 회원 가입도 필요 없습니다. 모든 앱은 6개 언어로 이용할 수 있습니다.</p>

<h2>내용 확인 방법</h2>
<ul>
<li><strong>블랙잭</strong>: 트레이너의 답(기본 전략)은 널리 공개된 기본 전략 표와 모든 칸을 하나씩 대조하는 시험으로 확인합니다. 하우스 엣지 등의 수치는 컴퓨터로 수천만 판을 시뮬레이션해서 구합니다.</li>
<li><strong>바카라</strong>: 점수 계산법과 세 번째 카드 규칙은 실제 테이블에서 쓰는 규칙을 바탕으로 합니다.</li>
<li><strong>포커</strong>: 자리별로 참여할 핸드 표는 일반적으로 쓰이는 방식을 바탕으로 만듭니다.</li>
<li><strong>규칙과 매너에 관한 글</strong>: 여러 자료로 확인한 뒤 씁니다. 규칙은 나라와 장소에 따라 다르므로, 글에 적은 것은 일반적인 예입니다.</li>
</ul>

<h2>만드는 방법</h2>
<p>이 사이트의 앱과 글은 운영자가 AI(Claude)의 도움을 받아 만듭니다. 내용은 운영자가 확인한 뒤 공개합니다. 잘못된 점을 발견하시면 <a href="./contact.html">문의</a>로 알려 주시면 감사하겠습니다.</p>

<h2>도박에 대해</h2>
<p>이 사이트는 게임의 구조를 배우기 위한 곳입니다. 이기는 방법을 알려 주거나 돈을 걸고 하는 것을 권하지 않습니다. 이 게임들은 어떻게 하든 오래 할수록 평균적으로 지게 되어 있습니다. 도박에 관한 규정은 나라와 지역마다 다르므로, 거주하시는 지역의 법령을 따라 주세요.</p>

<h2>운영자</h2>
<p>운영자: happytaro0103<br>
<a href="https://github.com/happytaro0103" target="_blank" rel="noopener noreferrer">GitHub 프로필</a></p>
<p>의견이나 오류 신고는 <a href="./contact.html">문의</a> 페이지로 보내 주세요.</p>
"""],
}


# トップページの「解説記事」の欄（アプリの一覧の下）。各アプリの記事の目次（攻略ガイド・解説ガイド）の 1〜5 番の記事の題名を写したもの。
# アプリ側で題名・ファイル名を変えたら、ここも直す。arts は [アプリのフォルダ, 記事の目次のファイル, [[記事のファイル, 題名], …]]
GUIDES = {
  'ja': dict(head='解説記事', lead='各ゲームのルールと考え方を、|記事でくわしく解説しています。', all='すべての記事を見る',
    arts=[
      ['blackjack', 'strategy-guide.html', [['blackjack-rules.html', 'ブラックジャックの基本ルール'], ['guide.html', '基本戦略（ベーシックストラテジー）とは'], ['hard-hands.html', 'ハードハンドの基本戦略'], ['soft-hands.html', 'ソフトハンドの基本戦略'], ['pairs.html', 'ペア（スプリット）の基本戦略']]],
      ['baccarat', 'guide.html', [['rules.html', 'バカラのルール'], ['points.html', '点数の数え方'], ['third-card.html', '3枚目のルール'], ['house-edge.html', '控除率と確率'], ['variants.html', '手数料なしの変種とサイドベット']]],
      ['poker', 'strategy-guide.html', [['poker-rules.html', 'テキサスホールデムの基本ルール'], ['hand-rankings.html', '役の強さ（ハンドランキング）'], ['positions.html', 'ポジション（席）が大事な理由'], ['starting-hands.html', '参加する手の選び方（ハンド表の読み方）'], ['postflop.html', 'フロップ以降の考え方']]],
    ]),
  'en': dict(head='Guides', lead='Read the rules of each game and the thinking behind each decision in detail.', all='See all articles',
    arts=[
      ['blackjack', 'strategy-guide.html', [['blackjack-rules.html', 'Blackjack Rules for Beginners'], ['guide.html', 'What Is Blackjack Basic Strategy?'], ['hard-hands.html', 'Basic Strategy for Hard Hands'], ['soft-hands.html', 'Basic Strategy for Soft Hands'], ['pairs.html', 'Basic Strategy for Pairs (When to Split)']]],
      ['baccarat', 'guide.html', [['rules.html', 'Baccarat Rules'], ['points.html', 'Counting Points'], ['third-card.html', 'The Third-Card Rule'], ['house-edge.html', 'House Edge and Odds'], ['variants.html', 'No-Commission Variants and Side Bets']]],
      ['poker', 'strategy-guide.html', [['poker-rules.html', "Texas Hold'em basic rules"], ['hand-rankings.html', 'Hand rankings'], ['positions.html', 'Why position matters'], ['starting-hands.html', 'Choosing hands to play (reading the hand chart)'], ['postflop.html', 'Playing after the flop']]],
    ]),
  'es': dict(head='Guías', lead='Lee en detalle las reglas de cada juego y el razonamiento de cada decisión.', all='Ver todos los artículos',
    arts=[
      ['blackjack', 'strategy-guide.html', [['blackjack-rules.html', 'Reglas del blackjack para principiantes'], ['guide.html', '¿Qué es la estrategia básica del blackjack?'], ['hard-hands.html', 'Estrategia básica para manos duras'], ['soft-hands.html', 'Estrategia básica para manos blandas'], ['pairs.html', 'Estrategia básica para parejas (cuándo separar)']]],
      ['baccarat', 'guide.html', [['rules.html', 'Reglas del baccarat'], ['points.html', 'Cómo contar los puntos'], ['third-card.html', 'La regla de la tercera carta'], ['house-edge.html', 'Ventaja de la casa y probabilidades'], ['variants.html', 'Variantes sin comisión y apuestas laterales']]],
      ['poker', 'strategy-guide.html', [['poker-rules.html', "Reglas básicas del Texas Hold'em"], ['hand-rankings.html', 'Ranking de jugadas'], ['positions.html', 'Por qué importa la posición'], ['starting-hands.html', 'Cómo elegir las manos que juegas (leer la tabla de manos)'], ['postflop.html', 'Cómo jugar después del flop']]],
    ]),
  'zh-Hant': dict(head='解說文章', lead='以文章詳細解說|各遊戲的規則與|判斷的想法。', all='查看全部文章',
    arts=[
      ['blackjack', 'strategy-guide.html', [['blackjack-rules.html', '21點基本規則（新手入門）'], ['guide.html', '什麼是21點基本策略？'], ['hard-hands.html', '硬牌的基本策略'], ['soft-hands.html', '軟牌的基本策略'], ['pairs.html', '對子的基本策略（何時分牌）']]],
      ['baccarat', 'guide.html', [['rules.html', '百家樂規則'], ['points.html', '點數的算法'], ['third-card.html', '第三張牌規則'], ['house-edge.html', '莊家優勢與機率'], ['variants.html', '免佣變種與邊注']]],
      ['poker', 'strategy-guide.html', [['poker-rules.html', '德州撲克的基本規則'], ['hand-rankings.html', '牌型大小'], ['positions.html', '為什麼位置很重要'], ['starting-hands.html', '如何選擇參與的手牌（起手牌表的看法）'], ['postflop.html', '翻牌以後的想法']]],
    ]),
  'ko': dict(head='해설 글', lead='각 게임의 규칙과 판단 방법을 글로 자세히 해설합니다.', all='모든 글 보기',
    arts=[
      ['blackjack', 'strategy-guide.html', [['blackjack-rules.html', '블랙잭 기본 규칙 (초보자용)'], ['guide.html', '블랙잭 기본 전략(베이식 스트래티지)이란?'], ['hard-hands.html', '하드 핸드의 기본 전략'], ['soft-hands.html', '소프트 핸드의 기본 전략'], ['pairs.html', '페어(스플릿)의 기본 전략']]],
      ['baccarat', 'guide.html', [['rules.html', '바카라 규칙'], ['points.html', '점수 세는 법'], ['third-card.html', '세 번째 카드 규칙'], ['house-edge.html', '하우스 엣지와 확률'], ['variants.html', '노 커미션 변형과 사이드 베팅']]],
      ['poker', 'strategy-guide.html', [['poker-rules.html', '텍사스 홀덤의 기본 규칙'], ['hand-rankings.html', '족보의 강함(핸드 랭킹)'], ['positions.html', '포지션(자리)이 중요한 이유'], ['starting-hands.html', '참여할 패 고르는 법(핸드 표 읽는 법)'], ['postflop.html', '플롭 이후의 생각']]],
    ]),
}
