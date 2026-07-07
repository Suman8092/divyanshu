import os
import re

ROOT = r"c:\Users\suman\Downloads\perez-personal-portfolio-template-2024-10-30-14-22-46-utc\light-version"

def read_file(path):
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        return f.read()

def write_file(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

# ============================================================
# INDEX.HTML
# ============================================================
index_path = os.path.join(ROOT, 'index.html')
content = read_file(index_path)

# 1. Services description
content = content.replace(
    'Synergistically seize front-end methods of empowerment without extensive core competencies.\n                            Progressively repurpose alternative platforms',
    'I help brands generate consistent revenue through strategic affiliate marketing, SEO, and performance campaigns \u2014 delivering real ROI, not just clicks.'
)
# Also try without exact whitespace
content = re.sub(
    r'Synergistically seize front-end methods of empowerment without extensive core competencies\.\s+Progressively repurpose alternative platforms',
    'I help brands generate consistent revenue through strategic affiliate marketing, SEO, and performance campaigns \u2014 delivering real ROI, not just clicks.',
    content
)

# 2. Testimonials - replace all 4 testimonial texts and names in index.html
# The testimonial texts use Unicode curly quotes
testimonial_replacements = [
    # text pattern, replacement text, name replacement
    (
        '\u201cEnergistically\n                                    build\n                                    alternative scenarios\n                                    via cross-unit applications. Credibly exploit\n                                    one-to-one strategic theme areas and clicks-and-mortar services\u201d',
        '\u201cDivyanshu helped us scale our affiliate revenue by 300% in just 6 months. His strategies are data-driven and results-focused. Highly recommend!\u201d'
    ),
    (
        '\u201cEnergistically\n                                    build\n                                    \u201cUnleash energistically build alternative scenarios via cross-unit build\n                                    efficient\n                                    initiatives for distinctive vortals. Synergistically strategize via adaptiv\u201d',
        '\u201cWorking with Divyanshu transformed our email marketing funnel. Our open rates doubled and conversions went through the roof. Exceptional work!\u201d'
    ),
    (
        '\u201cEnergistically\n                                    build\n                                    \u201cAliquam vehicula nunc facilisis tincidunt feugiat. Pellentesque sed viverra\n                                    nisi. Fusce\n                                    et\n                                    laoreet augue. Quisque pretium, ligula lectus semper urna. Aliquam vehicula.\u201d\n\n                                ',
        '\u201cHis SEO content strategy helped our website rank on the first page of Google within 3 months. A true digital marketing expert!\u201d'
    ),
    (
        '\u201cEnergistically\n                                    build\n                                    \u201cAliquam vehicula nunc facilisis tincidunt feugiat. Pellentesque sed viverra\n                                    nisi. Fusce\n                                    et\n                                    laoreet augue. Quisque pretium, ligula lectus semper urna. Aliquam vehicula.\u201d\n\n                                ',
        '\u201cDivyanshu\u2019s paid advertising expertise saved us thousands in ad spend while doubling our lead generation. He\u2019s the real deal!\u201d'
    ),
]

names = ['Rahul Sharma', 'Priya Mehta', 'Amit Singh', 'Neha Gupta']

# Replace testimonial texts using regex to handle whitespace variations
testimonial_text_patterns = [
    (r'\u201cEnergistically\s+build\s+alternative scenarios\s+via cross-unit applications\. Credibly exploit\s+one-to-one strategic theme areas and clicks-and-mortar services\u201d',
     '\u201cDivyanshu helped us scale our affiliate revenue by 300% in just 6 months. His strategies are data-driven and results-focused. Highly recommend!\u201d'),
    (r'\u201cEnergistically\s+build\s+\u201cUnleash energistically build alternative scenarios via cross-unit build\s+efficient\s+initiatives for distinctive vortals\. Synergistically strategize via adaptiv\u201d',
     '\u201cWorking with Divyanshu transformed our email marketing funnel. Our open rates doubled and conversions went through the roof. Exceptional work!\u201d'),
]

for pattern, replacement in testimonial_text_patterns:
    content = re.sub(pattern, replacement, content)

# Replace remaining Aliquam testimonials (there are 2 of them)
aliquam_replacement_count = [0]
aliquam_texts = [
    '\u201cHis SEO content strategy helped our website rank on the first page of Google within 3 months. A true digital marketing expert!\u201d',
    '\u201cDivyanshu\u2019s paid advertising expertise saved us thousands in ad spend while doubling our lead generation. He\u2019s the real deal!\u201d'
]

def replace_aliquam(m):
    idx = aliquam_replacement_count[0]
    aliquam_replacement_count[0] += 1
    if idx < len(aliquam_texts):
        return aliquam_texts[idx]
    return m.group(0)

content = re.sub(
    r'\u201cEnergistically\s+build\s+\u201cAliquam vehicula nunc facilisis tincidunt feugiat\..*?Aliquam vehicula\.\u201d\s*',
    replace_aliquam,
    content,
    flags=re.DOTALL
)

# Replace "Jhon Smith" names - there are 4 occurrences
name_idx = [0]
def replace_name(m):
    idx = name_idx[0]
    name_idx[0] += 1
    if idx < len(names):
        return ' ' + names[idx]
    return m.group(0)

content = re.sub(r'\s+Jhon Smith', replace_name, content)

# 3. Blog titles and categories in index.html
blog_data_index = [
    ('UI Design', 'Affiliate Marketing', '03 May 2019', '15 Jan 2024',
     r'<a href="blog-details\.html">Right-lo-left\s+behind development in mobile web design</a>',
     '<a href="blog-details.html">How I Generated \u20b95 Lakh Through Affiliate Marketing in 2023</a>'),
    ('UI Design', 'Email Marketing', '03 May 2019', '22 Feb 2024',
     r'<a href="blog-details\.html">Connect\s+craft: Reading\s+the smart experience</a>',
     '<a href="blog-details.html">Top 10 Email Marketing Strategies That Actually Work in 2024</a>'),
    ('UI Design', 'SEO', '03 May 2019', '10 Mar 2024',
     r'<a href="blog-details\.html">Ecoglow: Sustainable\s+skincare a brighter tomorrow</a>',
     '<a href="blog-details.html">The Complete Guide to SEO for Affiliate Marketers</a>'),
    ('UI Design', 'PPC', '03 May 2019', '05 Apr 2024',
     r'<a href="blog-details\.html">Right-lo-left behind\s+development in mobile web design</a>',
     '<a href="blog-details.html">How to Run Profitable PPC Campaigns on a Small Budget</a>'),
]

# Replace blog categories, dates and titles
# Do category+date replacements in blog section only
# Find the blog section
blog_section_match = re.search(r'(<!-- Blog Section Start -->.*?<!-- Blog Section End -->)', content, re.DOTALL)
if blog_section_match:
    blog_section = blog_section_match.group(1)
    orig_blog = blog_section
    
    categories = ['Affiliate Marketing', 'Email Marketing', 'SEO', 'PPC']
    dates = ['15 Jan 2024', '22 Feb 2024', '10 Mar 2024', '05 Apr 2024']
    titles = [
        'How I Generated \u20b95 Lakh Through Affiliate Marketing in 2023',
        'Top 10 Email Marketing Strategies That Actually Work in 2024',
        'The Complete Guide to SEO for Affiliate Marketers',
        'How to Run Profitable PPC Campaigns on a Small Budget',
    ]
    
    # Replace all "UI Design" -> categories in order
    cat_idx = [0]
    def replace_cat(m):
        i = cat_idx[0] % len(categories)
        cat_idx[0] += 1
        return '<a href="#">' + categories[i] + '</a>'
    blog_section = re.sub(r'<a href="#">UI Design</a>', replace_cat, blog_section)
    
    # Replace all "03 May 2019" -> dates in order
    date_idx = [0]
    def replace_date(m):
        i = date_idx[0] % len(dates)
        date_idx[0] += 1
        return '<a href="#">' + dates[i] + '</a>'
    blog_section = re.sub(r'<a href="#">03 May 2019</a>', replace_date, blog_section)
    
    # Replace blog titles
    blog_section = re.sub(
        r'<a href="blog-details\.html">Right-lo-left\s+behind development in mobile web design</a>',
        '<a href="blog-details.html">' + titles[0] + '</a>',
        blog_section
    )
    blog_section = re.sub(
        r'<a href="blog-details\.html">Connect\s+craft: Reading\s+the smart experience</a>',
        '<a href="blog-details.html">' + titles[1] + '</a>',
        blog_section
    )
    blog_section = re.sub(
        r'<a href="blog-details\.html">Ecoglow: Sustainable\s+skincare a brighter tomorrow</a>',
        '<a href="blog-details.html">' + titles[2] + '</a>',
        blog_section
    )
    blog_section = re.sub(
        r'<a href="blog-details\.html">Right-lo-left behind\s+development in mobile web design</a>',
        '<a href="blog-details.html">' + titles[3] + '</a>',
        blog_section
    )
    
    content = content.replace(orig_blog, blog_section)

# 4. Pricing section
content = content.replace(
    'Stay chill and pick your <span\n                                        class="position-relative circle-shape priceing-shape">pl</span>an',
    'Choose the right plan for your <span class="position-relative circle-shape priceing-shape">gr</span>owth'
)
content = re.sub(
    r'Stay chill and pick your\s+<span[^>]*priceing-shape[^>]*>pl</span>an',
    'Choose the right plan for your <span class="position-relative circle-shape priceing-shape">gr</span>owth',
    content
)

# Pricing labels, rates, hours
content = content.replace('>Basic<', '>Starter<', 1)
content = content.replace('>$48/h<', '>\u20b915K/mo<', 1)
content = content.replace('>Premium<', '>Growth<', 1)
content = content.replace('>Platinum<', '>Premium<', 1)

# Replace dollar prices for Growth and Premium plans
content = re.sub(r'\$60/h', lambda m, c=[0]: ['\u20b935K/mo', '\u20b975K/mo'][min(c[0], 1)] if not c.__setitem__(0, c[0]+1) else '', content)
# Simpler approach:
content = content.replace('>$60/h<', '>\u20b935K/mo<', 1)
content = content.replace('>$60/h<', '>\u20b975K/mo<', 1)

# Hours
content = content.replace('>20 hrs\n                                </h4>', '>10 hrs\n                                </h4>', 1)
content = content.replace('>30 hrs\n                                </h4>', '>20 hrs\n                                </h4>', 1)
content = content.replace('>20 hrs\n                                </h4>', '>40 hrs\n                                </h4>', 1)

# Pricing descriptions
content = re.sub(
    r'>10\s+hours per\s+week<',
    '>Basic affiliate setup + SEO audit<',
    content, count=1
)
content = re.sub(
    r'>15\s+hours per\s+week<',
    '>Full funnel + email + PPC campaigns<',
    content, count=1
)
content = re.sub(
    r'>80\s+hours per\s+week<',
    '>Complete digital marketing management<',
    content, count=1
)

# 5. Awards tab - replace all 4 awards
# The awards section has 4 items with "01X Developer Award" and year "2018"
awards_data = [
    ('2022', 'iDigitalpreneur Top Affiliate Award'),
    ('2023', 'Best Performance Marketer \u2013 Digital Summit'),
    ('2021', '\u20b95 Lakh Revenue Milestone \u2013 iDigitalpreneur'),
    ('2023', 'Leadership Conclave 4.0 \u2013 Speaker & Achiever'),
]

# Replace years and titles in awards tab
awards_section_match = re.search(r'(id="awards_tab".*?</div>\s*</div>\s*</div>\s*<!-- tabs end -->)', content, re.DOTALL)
if awards_section_match:
    awards_section = awards_section_match.group(1)
    orig_awards = awards_section
    
    award_year_idx = [0]
    def replace_award_year(m):
        i = award_year_idx[0]
        award_year_idx[0] += 1
        if i < len(awards_data):
            return awards_data[i][0]
        return m.group(0)
    awards_section = re.sub(r'\b2018\b', replace_award_year, awards_section)
    
    award_title_idx = [0]
    def replace_award_title(m):
        i = award_title_idx[0]
        award_title_idx[0] += 1
        if i < len(awards_data):
            indent = m.group(1)
            return indent + awards_data[i][1] + '\n' + indent[:-4]
        return m.group(0)
    awards_section = re.sub(
        r'(\s+)01X\s+Developer Award\s*',
        replace_award_title,
        awards_section
    )
    
    content = content.replace(orig_awards, awards_section)

write_file(index_path, content)
print("index.html updated")

# ============================================================
# ABOUT.HTML
# ============================================================
about_path = os.path.join(ROOT, 'about.html')
content = read_file(about_path)

# 1. Vision text
content = re.sub(
    r'That is where I come in\. A lover of words.*?making them want more\.',
    'I bring the strategy, the execution, and the results. Whether you\u2019re starting your affiliate journey or scaling an existing program, I create systems that consistently perform. My clients trust me because I treat their business like my own.',
    content,
    flags=re.DOTALL
)

# 2. Testimonials - same as index.html
content = re.sub(
    r'\u201cEnergistically\s+build\s+alternative scenarios\s+via cross-unit applications\. Credibly exploit\s+one-to-one strategic theme areas and clicks-and-mortar services\u201d',
    '\u201cDivyanshu helped us scale our affiliate revenue by 300% in just 6 months. His strategies are data-driven and results-focused. Highly recommend!\u201d',
    content
)
content = re.sub(
    r'\u201cEnergistically\s+build\s+\u201cUnleash energistically build alternative scenarios via cross-unit build\s+efficient\s+initiatives for distinctive vortals\. Synergistically strategize via adaptiv\u201d',
    '\u201cWorking with Divyanshu transformed our email marketing funnel. Our open rates doubled and conversions went through the roof. Exceptional work!\u201d',
    content
)

aliquam_about = [0]
aliquam_about_texts = [
    '\u201cHis SEO content strategy helped our website rank on the first page of Google within 3 months. A true digital marketing expert!\u201d',
    '\u201cDivyanshu\u2019s paid advertising expertise saved us thousands in ad spend while doubling our lead generation. He\u2019s the real deal!\u201d'
]
def replace_aliquam_about(m):
    idx = aliquam_about[0]
    aliquam_about[0] += 1
    if idx < len(aliquam_about_texts):
        return aliquam_about_texts[idx]
    return m.group(0)
content = re.sub(
    r'\u201cEnergistically\s+build\s+\u201cAliquam vehicula nunc facilisis tincidunt feugiat\..*?Aliquam vehicula\.\u201d\s*',
    replace_aliquam_about,
    content,
    flags=re.DOTALL
)

# Replace names
about_names = ['Rahul Sharma', 'Priya Mehta', 'Amit Singh', 'Neha Gupta']
aname_idx = [0]
def replace_name_about(m):
    idx = aname_idx[0]
    aname_idx[0] += 1
    if idx < len(about_names):
        return ' ' + about_names[idx]
    return m.group(0)
content = re.sub(r'\s+Jhon Smith', replace_name_about, content)

# 3. Awards
awards_about_match = re.search(r'(id="awards_tab".*?</div>\s*</div>\s*</div>)', content, re.DOTALL)
if awards_about_match:
    awards_about = awards_about_match.group(1)
    orig = awards_about
    
    yr_idx = [0]
    def rep_yr(m):
        i = yr_idx[0]; yr_idx[0] += 1
        return awards_data[i][0] if i < len(awards_data) else m.group(0)
    awards_about = re.sub(r'\b2018\b', rep_yr, awards_about)
    
    t_idx = [0]
    def rep_title(m):
        i = t_idx[0]; t_idx[0] += 1
        if i < len(awards_data):
            return m.group(1) + awards_data[i][1] + '\n' + m.group(1)[:-4]
        return m.group(0)
    awards_about = re.sub(r'(\s+)01X\s+Developer Award\s*', rep_title, awards_about)
    
    content = content.replace(orig, awards_about)

write_file(about_path, content)
print("about.html updated")

# ============================================================
# BLOG.HTML
# ============================================================
blog_path = os.path.join(ROOT, 'blog.html')
content = read_file(blog_path)

blog_categories_all = [
    'Affiliate Marketing', 'Email Marketing', 'SEO', 'PPC',
    'Affiliate Marketing', 'Email Marketing', 'SEO', 'Social Media'
]
blog_dates_all = [
    '15 Jan 2024', '22 Feb 2024', '10 Mar 2024', '05 Apr 2024',
    '20 May 2024', '08 Jun 2024', '15 Jul 2024', '01 Aug 2024'
]
blog_titles_all = [
    'How I Generated \u20b95 Lakh Through Affiliate Marketing in 2023',
    'Top 10 Email Marketing Strategies That Actually Work in 2024',
    'The Complete Guide to SEO for Affiliate Marketers',
    'How to Run Profitable PPC Campaigns on a Small Budget',
    '5 Proven Affiliate Niches That Made Me \u20b910 Lakh in 2024',
    'How to Build a 10,000 Subscriber Email List from Scratch',
    'Local SEO Secrets: Rank Your Business in India\u2019s Top Cities',
    'Instagram Reels Strategy That Got Me 50K Followers in 90 Days',
]

bcat_idx = [0]
def rep_bcat(m):
    i = bcat_idx[0] % len(blog_categories_all)
    bcat_idx[0] += 1
    return '<a href="#">' + blog_categories_all[i] + '</a>'
content = re.sub(r'<a href="#">UI Design</a>', rep_bcat, content)

bdate_idx = [0]
def rep_bdate(m):
    i = bdate_idx[0] % len(blog_dates_all)
    bdate_idx[0] += 1
    return '<a href="#">' + blog_dates_all[i] + '</a>'
content = re.sub(r'<a href="#">03 May 2019</a>', rep_bdate, content)

# Replace blog titles - blog.html has specific titles
old_titles = [
    r'<a href="blog-details\.html">Right-lo-left\s+behind development in mobile web design</a>',
    r'<a href="blog-details\.html">Connect\s+craft: Reading\s+the smart experience</a>',
    r'<a href="blog-details\.html">Ecoglow: Sustainable\s+skincare a brighter tomorrow</a>',
    r'<a href="blog-details\.html">Right-lo-left behind\s+development in mobile web design</a>',
]
btitle_idx = [0]
def rep_btitle(m):
    i = btitle_idx[0]
    btitle_idx[0] += 1
    if i < len(blog_titles_all):
        return '<a href="blog-details.html">' + blog_titles_all[i] + '</a>'
    return m.group(0)

# blog.html has 2 sets (items 1-4 repeat as 5-8)
for pat in old_titles:
    count_before = btitle_idx[0]
    content = re.sub(pat, rep_btitle, content)

# Handle remaining titles (5-8) - they reuse same patterns
# Reset and do second pass for remaining
remaining_titles = blog_titles_all[4:]
remaining_old = [
    r'<a href="blog-details\.html">Right-lo-left\s+behind development in mobile web design</a>',
    r'<a href="blog-details\.html">Connect\s+craft: Reading\s+the smart experience</a>',
    r'<a href="blog-details\.html">Ecoglow: Sustainable\s+skincare a brighter tomorrow</a>',
    r'<a href="blog-details\.html">Right-lo-left behind\s+development in mobile web design</a>',
]
for i, pat in enumerate(remaining_old):
    if i < len(remaining_titles):
        content = re.sub(pat, '<a href="blog-details.html">' + remaining_titles[i] + '</a>', content, count=1)

write_file(blog_path, content)
print("blog.html updated")

# ============================================================
# home.css - append responsive fixes
# ============================================================
css_path = os.path.join(ROOT, 'assets', 'css', 'pages', 'home.css')
css_content = read_file(css_path)

responsive_css = """
/* ========================= */
/* RESPONSIVE MOBILE FIXES   */
/* ========================= */
@media (max-width: 767px) {
  .contact-spin {
    display: none !important;
  }
  .service-contact-card-footer p {
    font-size: 0.875rem !important;
    line-height: 1.5 !important;
  }
}
@media (max-width: 575px) {
  .hero-title {
    font-size: 3rem !important;
  }
  .say-hello-email {
    font-size: 0.875rem !important;
    word-break: break-all !important;
  }
  .prcing-grid {
    grid-template-columns: 1fr !important;
  }
  .blog-grid {
    grid-template-columns: 1fr !important;
  }
}
"""

if 'RESPONSIVE MOBILE FIXES' not in css_content:
    css_content += responsive_css
    write_file(css_path, css_content)
    print("home.css updated")
else:
    print("home.css already has responsive fixes")

print("\nAll done!")
