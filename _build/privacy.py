"""Privacy policy and cookie texts (English and Georgian).

Each section is (heading, blocks); a block is a paragraph string or a list (rendered as <ul>).
Placeholders {company}, {id}, {address}, {email}, {phone}, {site}, {updated} are filled in by build.py.
"""

UPDATED = '2026-12-17'

PRIVACY = {
'en': {
 'title': 'Privacy policy',
 'lead': 'How Flexible LLC collects, uses and protects personal data of the visitors of {site} and of the people who contact us.',
 'updated': 'Last updated',
 'sections': [
  ('1. Who we are', [
    '{company} (identification number {id}), registered in Georgia, address: {address}, is the controller of the personal data described in this policy.',
    'Contact for any privacy question: {email}, {phone}.',
  ]),
  ('2. What data we collect', [
    'Data you give us when you send a request through the form on the site, call us, write to us by email or WhatsApp:',
    ['name and company;', 'phone number and email address;', 'the text of your message and the products you are interested in.'],
    'Technical data. The site is hosted on GitHub Pages (GitHub, Inc.). When you open a page, the hosting provider may process your IP address, browser type and the time of the request to deliver the page and keep the service secure.',
    'Cookies and similar storage, described in section 5.',
    'We do not ask for and do not want sensitive data (health, beliefs, etc.) — please do not send it to us.',
  ]),
  ('3. Why we use the data and on what basis', [
    ['to answer your request, prepare a quotation and agree on a delivery — steps taken at your request before a contract and our legitimate interest in responding;',
     'to perform a contract with you or your company;',
     'to keep accounting and tax records required by the legislation of Georgia;',
     'to understand how the site is used (analytics) — only if you allow it in the cookie settings.'],
    'We do not sell personal data and do not use it for automated decision-making.',
  ]),
  ('4. Who receives the data', [
    'Only our staff who handle your request, and service providers who work for us under their own security obligations:',
    ['GitHub, Inc. — website hosting;', 'FormSubmit (formsubmit.co) — delivers requests sent through the site form to our mailbox;', 'Namecheap, Inc. (Private Email) — our email service, to receive and answer your messages;',
     'WhatsApp (Meta Platforms) — only if you choose to contact us there;',
     'carriers, banks and accountants — when it is needed to deliver an order or meet legal duties.'],
    'Some of these providers store data outside Georgia (for example, in the United States). In that case we rely on the safeguards they provide, as allowed by the Law of Georgia on Personal Data Protection.',
    'Fonts and scripts of the site are served from our own domain, so opening a page does not send your data to font or advertising services.',
  ]),
  ('5. Cookies', [
    'A cookie is a small file that a website stores in your browser. We use as few as possible:',
    'COOKIE_TABLE',
    'Necessary storage is required for the site to work and cannot be switched off. Analytics and marketing cookies are not set unless you allow them. At the moment the site does not use any analytics or advertising cookies; if we add them, they will be listed here and will only work after your consent.',
    'You can change your choice at any time with the “Cookie settings” link at the bottom of every page, or delete cookies in your browser settings.',
  ]),
  ('6. How long we keep the data', [
    ['requests that did not lead to an order — up to 3 years after our last contact;',
     'data related to orders and contracts — for the period required by the tax and accounting legislation of Georgia;',
     'your cookie choice — 12 months, after which we ask again.'],
  ]),
  ('7. Your rights', [
    'Under the Law of Georgia on Personal Data Protection you have the right to:',
    ['know whether we process your data and get a copy of it;', 'have inaccurate data corrected;',
     'have your data deleted or its processing stopped or restricted;', 'receive your data in a portable format, where applicable;',
     'withdraw your consent at any time, without affecting processing done before;',
     'file a complaint with the Personal Data Protection Service of Georgia (pdps.ge).'],
    'To use these rights, write to {email}. We answer within the time limits set by law, usually within 10 working days.',
  ]),
  ('8. Security', [
    'The site works only over an encrypted HTTPS connection. Access to requests and customer data is limited to people who need it for their work.',
  ]),
  ('9. Changes to this policy', [
    'We may update this policy when our services or the law change. The date at the top shows the latest version.',
  ]),
 ],
 'cookies': [
   ('fx_consent', 'Necessary', 'Remembers your cookie choice', '12 months'),
   ('fx-lang (local storage)', 'Necessary', 'Remembers the chosen site language', 'until you clear it'),
   ('—', 'Analytics', 'Not used at the moment', '—'),
   ('—', 'Marketing', 'Not used at the moment', '—'),
 ],
 'cookie_head': ('Name', 'Type', 'Purpose', 'Kept for'),
},
'ka': {
 'title': 'კონფიდენციალურობის პოლიტიკა',
 'lead': 'როგორ აგროვებს, იყენებს და იცავს შპს „ფლექსიბლი“ {site}-ის სტუმრებისა და ჩვენთან დაკავშირებული პირების პერსონალურ მონაცემებს.',
 'updated': 'ბოლო განახლება',
 'sections': [
  ('1. ვინ ვართ', [
    '{company} (საიდენტიფიკაციო კოდი {id}), რეგისტრირებული საქართველოში, მისამართი: {address}, არის ამ პოლიტიკით აღწერილი პერსონალური მონაცემების დამმუშავებელი.',
    'კონფიდენციალურობასთან დაკავშირებული ნებისმიერი კითხვისთვის: {email}, {phone}.',
  ]),
  ('2. რა მონაცემებს ვაგროვებთ', [
    'მონაცემები, რომლებსაც თქვენ გვაწვდით, როცა საიტზე ფორმით აგზავნით მოთხოვნას, გვირეკავთ, გვწერთ ელფოსტით ან WhatsApp-ით:',
    ['სახელი და კომპანია;', 'ტელეფონის ნომერი და ელფოსტის მისამართი;', 'შეტყობინების ტექსტი და პროდუქტები, რომლებიც გაინტერესებთ.'],
    'ტექნიკური მონაცემები. საიტი განთავსებულია GitHub Pages-ზე (GitHub, Inc.). გვერდის გახსნისას ჰოსტინგის პროვაიდერმა შეიძლება დაამუშაოს თქვენი IP მისამართი, ბრაუზერის ტიპი და მოთხოვნის დრო, გვერდის მისაწოდებლად და სერვისის უსაფრთხოებისთვის.',
    'Cookie ფაილები და მსგავსი საცავი, აღწერილი მე-5 პუნქტში.',
    'ჩვენ არ ვითხოვთ განსაკუთრებული კატეგორიის მონაცემებს (ჯანმრთელობა, რწმენა და სხვ.) — გთხოვთ, ნუ გამოგვიგზავნით მათ.',
  ]),
  ('3. რისთვის ვიყენებთ მონაცემებს და რის საფუძველზე', [
    ['თქვენს მოთხოვნაზე პასუხის გასაცემად, კომერციული შეთავაზების მოსამზადებლად და მიწოდების შესათანხმებლად — თქვენი მოთხოვნით ხელშეკრულების დადებამდე გადადგმული ნაბიჯები და ჩვენი კანონიერი ინტერესი;',
     'თქვენთან ან თქვენს კომპანიასთან დადებული ხელშეკრულების შესასრულებლად;',
     'საქართველოს კანონმდებლობით მოთხოვნილი ბუღალტრული და საგადასახადო აღრიცხვისთვის;',
     'საიტის გამოყენების ანალიზისთვის — მხოლოდ იმ შემთხვევაში, თუ ამას cookie-ს პარამეტრებში დაუშვებთ.'],
    'ჩვენ არ ვყიდით პერსონალურ მონაცემებს და არ ვიყენებთ მათ ავტომატიზებული გადაწყვეტილებების მისაღებად.',
  ]),
  ('4. ვინ იღებს მონაცემებს', [
    'მხოლოდ ჩვენი თანამშრომლები, რომლებიც თქვენს მოთხოვნას ამუშავებენ, და მომსახურების მიმწოდებლები, რომლებიც ჩვენთვის მუშაობენ საკუთარი უსაფრთხოების ვალდებულებებით:',
    ['GitHub, Inc. — საიტის ჰოსტინგი;', 'FormSubmit (formsubmit.co) — საიტის ფორმით გაგზავნილ მოთხოვნებს ჩვენს საფოსტო ყუთში აწვდის;', 'Namecheap, Inc. (Private Email) — ჩვენი ელფოსტის სერვისი, შეტყობინებების მისაღებად და პასუხისთვის;',
     'WhatsApp (Meta Platforms) — მხოლოდ თუ იქ დაგვიკავშირდებით;',
     'გადამზიდავები, ბანკები და ბუღალტრები — როცა ეს საჭიროა შეკვეთის მისაწოდებლად ან კანონით დაკისრებული მოვალეობების შესასრულებლად.'],
    'ზოგიერთი მათგანი მონაცემებს საქართველოს ფარგლებს გარეთ ინახავს (მაგალითად, აშშ-ში). ასეთ შემთხვევაში ვეყრდნობით მათ მიერ უზრუნველყოფილ გარანტიებს, როგორც ამას „პერსონალურ მონაცემთა დაცვის შესახებ“ საქართველოს კანონი უშვებს.',
    'საიტის შრიფტები და სკრიპტები ჩვენივე დომენიდან იტვირთება, ამიტომ გვერდის გახსნისას თქვენი მონაცემები შრიფტების ან სარეკლამო სერვისებს არ ეგზავნება.',
  ]),
  ('5. Cookie ფაილები', [
    'Cookie არის პატარა ფაილი, რომელსაც საიტი თქვენს ბრაუზერში ინახავს. ჩვენ მათ მინიმალურად ვიყენებთ:',
    'COOKIE_TABLE',
    'აუცილებელი საცავი საიტის მუშაობისთვისაა საჭირო და მისი გამორთვა შეუძლებელია. ანალიტიკური და მარკეტინგული cookie არ ინახება, სანამ ამას არ დაუშვებთ. ამ ეტაპზე საიტი არ იყენებს ანალიტიკურ ან სარეკლამო cookie-ს; თუ მათ დავამატებთ, ისინი აქ იქნება ჩამოთვლილი და მხოლოდ თქვენი თანხმობის შემდეგ იმუშავებს.',
    'არჩევანის შეცვლა ნებისმიერ დროს შეგიძლიათ ბმულით „Cookie-ს პარამეტრები“ ყოველი გვერდის ბოლოში, ან cookie-ს წაშლით ბრაუზერის პარამეტრებში.',
  ]),
  ('6. რამდენ ხანს ვინახავთ მონაცემებს', [
    ['მოთხოვნები, რომლებსაც შეკვეთა არ მოჰყოლია — ბოლო კონტაქტიდან 3 წლამდე;',
     'შეკვეთებთან და ხელშეკრულებებთან დაკავშირებული მონაცემები — საქართველოს საგადასახადო და ბუღალტრული კანონმდებლობით დადგენილი ვადით;',
     'თქვენი არჩევანი cookie-ს შესახებ — 12 თვე, რის შემდეგაც ხელახლა გკითხავთ.'],
  ]),
  ('7. თქვენი უფლებები', [
    '„პერსონალურ მონაცემთა დაცვის შესახებ“ საქართველოს კანონის თანახმად, თქვენ გაქვთ უფლება:',
    ['გაიგოთ, ვამუშავებთ თუ არა თქვენს მონაცემებს, და მიიღოთ მათი ასლი;', 'მოითხოვოთ არაზუსტი მონაცემების გასწორება;',
     'მოითხოვოთ მონაცემების წაშლა ან დამუშავების შეწყვეტა ან შეზღუდვა;', 'მიიღოთ თქვენი მონაცემები გადატანად ფორმატში, სადაც ეს გამოიყენება;',
     'ნებისმიერ დროს გამოიხმოთ თანხმობა, რაც არ მოქმედებს მანამდე განხორციელებულ დამუშავებაზე;',
     'საჩივრით მიმართოთ საქართველოს პერსონალურ მონაცემთა დაცვის სამსახურს (pdps.ge).'],
    'ამ უფლებების გამოსაყენებლად მოგვწერეთ: {email}. გიპასუხებთ კანონით დადგენილ ვადაში, ჩვეულებრივ 10 სამუშაო დღის განმავლობაში.',
  ]),
  ('8. უსაფრთხოება', [
    'საიტი მუშაობს მხოლოდ დაშიფრული HTTPS კავშირით. მოთხოვნებსა და მომხმარებელთა მონაცემებზე წვდომა აქვთ მხოლოდ იმ პირებს, ვისაც ეს სამუშაოსთვის სჭირდება.',
  ]),
  ('9. პოლიტიკის ცვლილებები', [
    'შეიძლება განვაახლოთ ეს პოლიტიკა, როცა ჩვენი მომსახურება ან კანონმდებლობა შეიცვლება. ზემოთ მითითებული თარიღი აჩვენებს უახლეს ვერსიას.',
  ]),
 ],
 'cookies': [
   ('fx_consent', 'აუცილებელი', 'იმახსოვრებს თქვენს არჩევანს cookie-ს შესახებ', '12 თვე'),
   ('fx-lang (local storage)', 'აუცილებელი', 'იმახსოვრებს საიტის არჩეულ ენას', 'წაშლამდე'),
   ('—', 'ანალიტიკა', 'ამჟამად არ გამოიყენება', '—'),
   ('—', 'მარკეტინგი', 'ამჟამად არ გამოიყენება', '—'),
 ],
 'cookie_head': ('სახელი', 'ტიპი', 'დანიშნულება', 'შენახვის ვადა'),
},
}

# cookie banner texts
BANNER = {
 'en': {'ck_h': 'We value your privacy', 'ck_p': 'We use only the storage needed for the site to work. With your permission we may also use analytics cookies to improve the site.',
        'ck_all': 'Accept all', 'ck_nec': 'Necessary only', 'ck_set': 'Settings', 'ck_save': 'Save choice',
        'ck_more': 'Privacy policy', 'ck_link': 'Cookie settings',
        'ck_cats': [('necessary', 'Necessary', 'Language and your cookie choice. Always on.'),
                    ('analytics', 'Analytics', 'Anonymous statistics of visits. Not used at the moment.'),
                    ('marketing', 'Marketing', 'Advertising and remarketing. Not used at the moment.')],
        'f_consent': 'By sending the form you agree to the processing of your data under our {link}.', 'f_link': 'privacy policy'},
 'ka': {'ck_h': 'ჩვენთვის მნიშვნელოვანია თქვენი კონფიდენციალურობა', 'ck_p': 'ვიყენებთ მხოლოდ საიტის მუშაობისთვის აუცილებელ საცავს. თქვენი ნებართვით შეიძლება გამოვიყენოთ ანალიტიკური cookie საიტის გასაუმჯობესებლად.',
        'ck_all': 'ყველას დაშვება', 'ck_nec': 'მხოლოდ აუცილებელი', 'ck_set': 'პარამეტრები', 'ck_save': 'არჩევანის შენახვა',
        'ck_more': 'კონფიდენციალურობის პოლიტიკა', 'ck_link': 'Cookie-ს პარამეტრები',
        'ck_cats': [('necessary', 'აუცილებელი', 'ენა და თქვენი არჩევანი cookie-ს შესახებ. ყოველთვის ჩართულია.'),
                    ('analytics', 'ანალიტიკა', 'ვიზიტების ანონიმური სტატისტიკა. ამჟამად არ გამოიყენება.'),
                    ('marketing', 'მარკეტინგი', 'რეკლამა და რემარკეტინგი. ამჟამად არ გამოიყენება.')],
        'f_consent': 'ფორმის გაგზავნით თანხმდებით თქვენი მონაცემების დამუშავებას ჩვენი {link} შესაბამისად.', 'f_link': 'კონფიდენციალურობის პოლიტიკის'},
}
