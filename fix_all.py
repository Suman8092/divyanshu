root = r'c:\Users\suman\Downloads\perez-personal-portfolio-template-2024-10-30-14-22-46-utc\light-version'
N = '\r\n'  # CRLF line ending

def read_bin(path):
    with open(path, 'rb') as f:
        return f.read()

def write_bin(path, data):
    with open(path, 'wb') as f:
        f.write(data)

def rep(data, old, new):
    old_b = old.encode('utf-8')
    new_b = new.encode('utf-8')
    if old_b in data:
        print(f"  REPLACED: {old[:50]!r}")
        return data.replace(old_b, new_b)
    else:
        print(f"  NOT FOUND: {old[:60]!r}")
        return data

# =============== INDEX.HTML ===============
print("=== index.html ===")
path = root + r'\index.html'
c = read_bin(path)

# 1. Testimonial 1 text
c = rep(c,
    f'"Energistically{N}                                    build{N}                                    alternative scenarios{N}                                    via cross-unit applications. Credibly exploit{N}                                    one-to-one strategic theme areas and clicks-and-mortar services"',
    '"Divyanshu helped us scale our affiliate revenue by 300% in just 6 months. His strategies are data-driven and results-focused. Highly recommend!"'
)

# 2. Testimonial 1 name
c = rep(c, f'</span> Jhon Smith{N}                                </h4>{N}                            </div>{N}                            <div class="swiper-slide">{N}                                <span class="d-inline-block qotation-icon">',
    f'</span> Rahul Sharma{N}                                </h4>{N}                            </div>{N}                            <div class="swiper-slide">{N}                                <span class="d-inline-block qotation-icon">'
)

write_bin(path, c)
print("index.html step1 saved")
