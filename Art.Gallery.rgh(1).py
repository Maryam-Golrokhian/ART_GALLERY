from enum import Enum
# وارد کردن Enum که به ما اجازه می‌دهد یک مجموعه ثابت از مقادیر تعریف کنیم
# اینجا برای دسته‌بندی انواع هنر استفاده می‌شود

class ArtType(Enum):
    photography = "photography"   # عکاسی
    painting = "painting"         # نقاشی
    sculpture = "sculpture"       # مجسمه‌سازی
    mural = "mural"               # نقاشی دیواری (Murals)
    digital_art = "digital_art"   # هنر دیجیتال
    ceramic = "ceramic"           # سرامیک
    printmaking = "printmaking"   # چاپ دستی یا چاپ‌سازی
    textile = "textile"           # هنرهای پارچه‌ای و نساجی
    collage = "collage"           # کلاژ (ترکیب چند ماده و تصویر)
    installation = "installation" # نصب هنری (آثار سه‌بعدی و ترکیبی)
    unknown = "unknown"           # نوع نامشخص یا نامعلوم . گرچه همه ی هنر ها تعریف شده اند


class Artwork:
    # کلاس پایه برای همه آثار هنری با مشخصات عمومی مشترک
    
    def __init__(self, title, art_type, year, artist_name, price):
        self.title = title.upper()
        # عنوان اثر رو به حروف بزرگ تبدیل می‌کنیم تا استاندارد باشد و خوانایی بهتر شود
        self.art_type = art_type
        # نوع اثر که یکی از مقادیر Enum ArtType است (مثلا painting یا sculpture)
        self.year = year
        # سال ساخت اثر
        self.artist_name = artist_name
        # نام هنرمند سازنده اثر
        self.price = price
        # قیمت اثر
        self.specific_attrs = {}
        # دیکشنری خالی که ویژگی‌های مخصوص به هر نوع اثر در آن ذخیره می‌شود


    def add_attribute(self, key, value):
        # متدی برای افزودن ویژگی‌های خاص اثر
        self.specific_attrs[key] = value

    def art_info(self):
        # متدی که اطلاعات کلی اثر و ویژگی‌های خاص آن را به صورت رشته بازمی‌گرداند
        info = [
            f"title: {self.title}",
            f"type: {self.art_type.value}",
            f"year: {self.year}",
            f"artist: {self.artist_name}",
            f"price: {self.price}"
        ]
        for attr, value in self.specific_attrs.items():
        # اینجا داریم روی همه کلیدها و مقادیر دیکشنری specific_attrs که ویژگی‌های اختصاصی اثر هستند، می‌چرخیم
            info.append(f"{attr}: {value}")
        # هر ویژگی (کلید) و مقدارش رو به لیست info اضافه می‌کنیم به صورت "کلید: مقدار"
        return "\n".join(info)
        # در نهایت همه عناصر لیست info رو با علامت خط جدید "\n" به هم می‌چسبونیم و به صورت یک رشته کامل برمی‌گردونیم

    
    def __str__(self):
        # همین کار را با متد str .انجام می‌دهد تا وقتی چاپ می‌شود، اطلاعات کامل نشان داده شود
        info = [
            f"title: {self.title}",
            f"type: {self.art_type.value}",
            f"year: {self.year}",
            f"artist: {self.artist_name}",
            f"price: {self.price}"
        ]
        for attr, value in self.specific_attrs.items():
            info.append(f"{attr}: {value}")
        return "\n".join(info)


# حالا می‌رسیم به کلاس‌های فرزند که برای هر نوع اثر ویژگی‌های خاص خودشون رو دارند

class Photography(Artwork):
    # کلاس عکاسی که از Artwork ارث می‌برد و ویژگی‌های خاص عکاسی را تعریف می‌کند
    
    default_attrs = {
        "style": "unknown",    # سبک عکس (مثلاً پرتره، طبیعت، مستند و ...)
        "technique": "unknown",# تکنیک عکاسی (مثلاً دیجیتال، فیلمی، نوردهی بلند و ...)
        "subject": "unknown"   # موضوع عکس (مثلاً انسان، مناظر، حیوانات و ...)
    }

    def __init__(self, title, year, artist_name, price, **kwargs):
        # سازنده با پارامترهای معمول و kwargs برای ویژگی‌های اضافه
        super().__init__(title, ArtType.photography, year, artist_name, price)
        # مقداردهی اولیه ویژگی‌های مخصوص عکاسی با ترکیب پیش‌ فرض و مقادیر داده شده
        self.specific_attrs = {**self.default_attrs, **kwargs}
        # اینجا داریم دوتا دیکشنری رو با هم ترکیب می‌کنیم:
            # 1- دیکشنری پیش‌ فرض ویژگی‌ها (self.default_attrs) که مقادیر اولیه هر ویژگی را دارد
            # 2- دیکشنری kwargs که شامل ویژگی‌هایی است که کاربر هنگام ساختن شیء می‌دهد
            # با استفاده از ** هر دو دیکشنری باز می‌شوند و کلید-مقدارهایشان وارد دیکشنری جدید می‌شود
            # اگر یک کلید هم در هر دو وجود داشته باشد، مقدار داخل kwargs جایگزین مقدار پیش‌فرض می‌شود
            # در نهایت self.specific_attrs یک دیکشنری کامل و به‌روز از ویژگی‌های اثر است که شامل مقادیر پیش‌فرض و سفارشی است



class Painting(Artwork):
    # کلاس نقاشی که ویژگی‌های مخصوص نقاشی دارد

    default_attrs = {
        "style": "unknown",    # سبک نقاشی (مثلاً رئالیسم، آبستره، امپرسیونیسم و ...)
        "medium": "unknown",   # رسانه یا مواد استفاده شده (مثلاً رنگ روغن، آبرنگ، اکریلیک)
        "dimension": "unknown" # ابعاد اثر (مثلاً 40x60 سانتی‌متر)
    }
    
    def __init__(self, title, year, artist_name, price, **kwargs):
        super().__init__(title, ArtType.painting, year, artist_name, price)
        self.specific_attrs = {**self.default_attrs, **kwargs}
        # مشابه کلاس فرزند اول

class Sculpture(Artwork):
    # کلاس مجسمه‌سازی که ویژگی‌های خاص مثل مواد، وزن و ابعاد دارد

    default_attrs = {
        "style": "unknown",      # سبک مجسمه (مثلاً کلاسیک، مدرن، انتزاعی و ...)
        "material": "unknown",   # ماده ساخت (مثلاً برنز، سنگ، چوب)
        "dimension": "unknown",  # ابعاد اثر (مثلاً ارتفاع، عرض و عمق)
        "weight": "unknown"      # وزن مجسمه (مثلاً به کیلوگرم)
    }

    def __init__(self, title, year, artist_name, price, **kwargs):
        super().__init__(title, ArtType.sculpture, year, artist_name, price)
        self.specific_attrs = {**self.default_attrs, **kwargs}
        # مشابه کلاس فرزند اول

class Mural(Artwork):
    # نقاشی‌های دیواری که بیشتر درباره تم، مکان و مساحت شناخته می‌شوند

    default_attrs = {
        "theme": "unknown",   # موضوع یا مضمون نقاشی دیواری
        "location": "unknown",# محل نصب یا مکان اثر (مثلاً دیوار شمالی مدرسه)
        "area": "unknown"     # مساحت یا اندازه منطقه تحت پوشش (مثلاً متر مربع)
    }

    def __init__(self, title, year, artist_name, price, **kwargs):
        super().__init__(title, ArtType.mural, year, artist_name, price)
        self.specific_attrs = {**self.default_attrs, **kwargs}
        # مشابه کلاس فرزند اول

class DigitalArt(Artwork):
    # هنر دیجیتال که ویژگی‌های خاص نرم‌افزاری و فرمت دارد

    default_attrs = {
        "software": "unknown",   # نرم‌افزاری که اثر با آن ساخته شده (مثلاً Photoshop، Blender)
        "resolution": "unknown", # کیفیت و رزولوشن اثر (مثلاً 300 dpi)
        "file_format": "unknown" # فرمت فایل دیجیتال (مثلاً JPG، PNG، MP4)
    }

    def __init__(self, title, year, artist_name, price, **kwargs):
        super().__init__(title, ArtType.digital_art, year, artist_name, price)
        self.specific_attrs = {**self.default_attrs, **kwargs}
        # مشابه کلاس فرزند اول

class Ceramic(Artwork):
    # هنر سرامیک که ویژگی‌هایی مثل نوع خاک رس و تکنیک پخت دارد

    default_attrs = {
        "clay_type": "unknown",       # نوع خاک رس (مثلاً خاک رس سفید، خاک رس قرمز)
        "firing_technique": "unknown",# روش پخت (مثلاً کوره چوب، کوره الکتریکی)
        "glaze": "unknown"            # نوع لعاب استفاده شده (مثلاً براق، مات)
    }

    def __init__(self, title, year, artist_name, price, **kwargs):
        super().__init__(title, ArtType.ceramic, year, artist_name, price)
        self.specific_attrs = {**self.default_attrs, **kwargs}
        # مشابه کلاس فرزند اول

class Printmaking(Artwork):
    # چاپ‌سازی که ویژگی‌هایی مثل نوع چاپ و جوهر دارد

    default_attrs = {
        "print_type": "unknown", # نوع چاپ (مثلاً لیتوگرافی، حکاکی روی چوب)
        "edition": "unknown",    # تعداد نسخه‌ها یا چاپ‌ها (مثلاً چاپ محدود 50 عدد)
        "ink": "unknown"         # نوع جوهر استفاده شده
    }

    def __init__(self, title, year, artist_name, price, **kwargs):
        super().__init__(title, ArtType.printmaking, year, artist_name, price)
        self.specific_attrs = {**self.default_attrs, **kwargs}
        # مشابه کلاس فرزند اول

class Textile(Artwork):
    # هنرهای پارچه‌ای و نساجی با ویژگی‌هایی مثل تکنیک و طرح

    default_attrs = {
        "technique": "unknown", # تکنیک ساخت (مثلاً بافت، گلدوزی)
        "material": "unknown",  # جنس پارچه (مثلاً پنبه، ابریشم)
        "pattern": "unknown"    # طرح روی پارچه (مثلاً گلدار، هندسی)
    }

    def __init__(self, title, year, artist_name, price, **kwargs):
        super().__init__(title, ArtType.textile, year, artist_name, price)
        self.specific_attrs = {**self.default_attrs, **kwargs}
        # مشابه کلاس فرزند اول

class Collage(Artwork):
    # آثار کلاژ که با ترکیب مواد مختلف ساخته می‌شوند

    default_attrs = {
        "materials": "unknown", # مواد استفاده شده (مثلاً کاغذ، عکس، پارچه)
        "theme": "unknown"      # موضوع کلی کلاژ
    }

    def __init__(self, title, year, artist_name, price, **kwargs):
        super().__init__(title, ArtType.collage, year, artist_name, price)
        self.specific_attrs = {**self.default_attrs, **kwargs}
        # مشابه کلاس فرزند اول

class Installation(Artwork):
    # آثار نصب و نمایش که فضای خاصی را اشغال می‌کنند

    default_attrs = {
        "components": "unknown", # اجزای تشکیل‌دهنده اثر (مثلاً نور، مجسمه، صدا)
        "space_size": "unknown"  # اندازه فضای مورد نیاز یا ابعاد کلی اثر
    }

    def __init__(self, title, year, artist_name, price, **kwargs):
        super().__init__(title, ArtType.installation, year, artist_name, price)
        self.specific_attrs = {**self.default_attrs, **kwargs}
        # مشابه کلاس فرزند اول


        
#برای آزمایش
art1 = Photography(
    "Starry Night", 
    2022, 
    "Vincent van Gogh", 
    2500.00,
    style="Landscape", 
    technique="Long Exposure", 
    subject="Night Sky"
)

art2 = Painting(
    "Mona Lisa", 
    1503, 
    "Leonardo da Vinci", 
    860000000.00,
    style="Renaissance", 
    medium="Oil on poplar", 
    dimension="77 cm × 53 cm"
)

art3 = Sculpture(
    "David", 
    1504, 
    "Michelangelo", 
    50000000.00,
    style="Renaissance", 
    material="Marble", 
    dimension="5.17 meters", 
    weight="6 tons"
)

art4 = DigitalArt(
    "AI Dreams", 
    2023, 
    "Sarah Digital", 
    1200.00,
    software="Photoshop", 
    resolution="4K", 
    file_format="PNG"
)

art5 = Painting(
    "The Scream", 
    1893, 
    "Edvard Munch", 
    120000000.00,
    style="Expressionism", 
    medium="Oil, tempera, pastel", 
    dimension="91 cm × 73.5 cm"
)

art6 = Photography(
    "Urban Life", 
    2021, 
    "Alex Johnson", 
    800.00,
    style="Street", 
    technique="Black and White", 
    subject="City"
)

art7 = Painting(
    "The Starry Night", 
    1889, 
    "Vincent van Gogh", 
    100000000.00,
    style="Post-Impressionism", 
    medium="Oil on canvas", 
    dimension="73.7 cm × 92.1 cm"
)

art8 = Painting(
    "Sunflowers", 
    1888, 
    "Vincent van Gogh", 
    85000000.00,
    style="Post-Impressionism", 
    medium="Oil on canvas", 
    dimension="92.1 cm × 73 cm"
)

art9 = Painting(
    "The Potato Eaters", 
    1885, 
    "Vincent van Gogh", 
    60000000.00,
    style="Realism", 
    medium="Oil on canvas", 
    dimension="82 cm × 114 cm"
)

art10 = Painting(
    "The Last Supper", 
    1498, 
    "Leonardo da Vinci", 
    450000000.00,
    style="Renaissance", 
    medium="Tempera on gesso", 
    dimension="460 cm × 880 cm"
)

art11 = Painting(
    "Guernica", 
    1937, 
    "Pablo Picasso", 
    200000000.00,
    style="Cubism", 
    medium="Oil on canvas", 
    dimension="3.5 m × 7.8 m"
)

art12 = Sculpture(
    "Chicago Picasso", 
    1967, 
    "Pablo Picasso", 
    15000000.00,
    style="Cubism", 
    material="Steel", 
    dimension="15.2 meters", 
    weight="160 tons"
)

art13 = Ceramic(
    "Picasso Ceramic Vase", 
    1950, 
    "Pablo Picasso", 
    500000.00,
    clay_type="Earthenware", 
    firing_technique="Oxidation", 
    glaze="Colorful"
)

art14 = Photography(
    "Migrant Mother", 
    1936, 
    "Dorothea Lange", 
    2500000.00,
    style="Documentary", 
    technique="Gelatin silver print", 
    subject="Depression era"
)

art15 = DigitalArt(
    "Neural Dreams", 
    2023, 
    "Alex Chen", 
    3500.00,
    software="AI Generator", 
    resolution="8K", 
    file_format="Digital"
)

art16 = Installation(
    "The Weather Project", 
    2003, 
    "Olafur Eliasson", 
    4500000.00,
    components="Steel, mirrors, light", 
    space_size="Turbine Hall"
)

art17 = Textile(
    "Woven Memories", 
    2020, 
    "Anni Albers", 
    120000.00,
    technique="Weaving", 
    material="Wool and cotton", 
    pattern="Geometric"
)

      #یک کلاس برای ذخیره اعضای همه ی کلاس ها تا تابع های مختلف برای مدیریت گالری تعریف بشه :
class Gallery:

    def __init__(self):
              #یک لیست برای ریختن همه اطلاعات به صورت اعضای یک کلاس :
        self.artworks = []  
        #یک تابع برای اضافه کردن اعضا به لیست بزرگ :
    def add_artwork(self, artwork):   
        self.artworks.append(artwork)
    # اسم هارو لاورکیس می کند تا راحت مقایسه شود و کوچکی و بزرگی تاثیری نداشته باشد و سپس عضوری از کلاس که شرط برایش برقرار است باز می گرداند :
    def search_by_artist(self, artist_name):   
        for art in self.artworks :
            if art.artist_name.lower() == artist_name.lower() :
                return art
    # مجموع قیمت ها در تمام لیست را بر می گرداند :
    def get_total_value(self):  
            return sum(art.price for art in self.artworks)
    
    # با مقایسه قیمت ها آرتی ک بیشترین قیمت را دارد باز می گرداند :
    def get_artworks_above_price(self, min_price): 
             return [art for art in self.artworks if art.price > min_price] 


    #defining save to file function for gallery class 
    def save_to_file(self, filename="artwork.txt"):  
        try:
            f = open(filename, "w") # opening the file as f in writing mode
            for art in self.artworks:  
                f.write(art.art_info() + "\n\n")  # جدا کردن newline
                # writing aech artwork's info in file(f)
            f.close()
            print(f"Artworks saved to {filename} successfully!")
        except Exception as e:
            # managinig errors like (fileNotFound or input output error)
            print(f"Error saving file: {e}")

    #defining load file fuction in class galerry
    def load_from_file(self, filename="artwork.txt", clear_list = True): 
        if clear_list == True :
            self.artworks = []
        try:
            #open file
            file = open(filename,"r")
            #read and remove spaces to prevent from potential errors
            content = file.read().strip()
            file.close()
            #split into blocks
            blocks = content.split("\n\n")
            filtered_blocks = []
            for block in blocks :
                if block.strip() :
                    filtered_blocks.append(block)
            #split blocks into lines
            
            for block in filtered_blocks :
                data = {} #define a dictionary to save classes's data in
                lines = block.split("\n")
                #get key and value from each line
                for line in lines :
                    if ":" in line:
                        parts = line.split(":",1)
                        key = parts[0].strip().lower()
                        value = parts[1].strip()
                        data[key] = value
                #recreate datas as classes in file
                #define general attributs

                title = data.get("title" , "")
                # get title from data dictionary , if title's key not found define title as empty string 
                art_type_str = data.get("type", "").lower()
                artist_name = data.get("artist" , "")
                # doing the same thing as titlt for defining other attributes
                try :
                    year = int(data.get("year" , "0"))
                    # preventing any valueerrors in case of data enteres with wrong value or type
                except ValueError :
                    year = 0
                try :
                    price = float(data.get("price" , "0.0"))
                except ValueError :
                    price = 0.0
                try :
                    art_type = ArtType(art_type_str)
                    # preventing keyerrors in case of encountering with unidentified art type class
                except ValueError :
                    art_type = ArtType.unknown

                kwargs = {key : value for key ,value in data.items() if key not in {"title","type","artist","year","price"}}
                # identifying key arguments with unidentified attributes in default classes
                                

                #define specific attributs
                if art_type == ArtType.photography :
                    artwork = Photography(title,year,artist_name,price,**kwargs)
                elif art_type == ArtType.painting :
                    artwork = Painting(title,year,artist_name,price,**kwargs)
                elif art_type == ArtType.sculpture :
                    artwork = Sculpture(title,year,artist_name,price,**kwargs)
                elif art_type == ArtType.mural :
                    artwork = Mural(title,year,artist_name,price,**kwargs)
                elif art_type == ArtType.digital_art :
                    artwork = DigitalArt(title,year,artist_name,price,**kwargs)
                elif art_type == ArtType.ceramic :
                    artwork = Ceramic(title,year,artist_name,price,**kwargs)
                elif art_type == ArtType.printmaking :
                    artwork = Printmaking(title,year,artist_name,price,**kwargs)
                elif art_type == ArtType.textile :
                    artwork = Textile(title,year,artist_name,price,**kwargs)
                elif art_type == ArtType.collage :
                    artwork = Collage(title,year,artist_name,price,**kwargs)
                elif art_type == ArtType.installation :
                    artwork = Installation(title,year,artist_name,price,**kwargs)
                else :
                    artwork = Artwork(title,year,artist_name,price)
                    for k,v in kwargs.items() :
                        artwork.add_attribute(k, v)
                #add all recreated classes to file
                self.artworks.append(artwork)
            print(f"file {filename} is seccesfully loaded with {len(filtered_blocks)} artworks!")

        except Exception as e :
                print(f"Error loading file: {e}")


# گرفتن زمان فعلی برای ساختن اسم فایل گزارش
from datetime import datetime  
# برای استفاده از تاریخ و زمان

# ایجاد یک گالری جدید (نمونه‌ای از کلاس Gallery)
gallery = Gallery()
# اضافه کردن اولین اثر هنری (art1) به لیست آثار گالری
gallery.add_artwork(art1)
# اضافه کردن اولین اثر هنری (art2) به لیست آثار گالری
gallery.add_artwork(art2)

# زمان فعلی رو به فرمت ساده درمیاریم که تو اسم فایل استفاده کنیم
time_now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")  # مثل: 2025-09-09_20-30-00

# ساختن اسم فایل گزارش با زمان فعلی
report_filename = f"artwork_report_{time_now}.txt"  # مثل: artwork_report_2025-09-09_20-30-00.txt

try:
    # باز کردن فایل برای نوشتن (اگه وجود نداشته باشه خودش می‌سازه)
    report_file = open(report_filename, "w", encoding="utf-8")
    #کد گذاری utf_8 برای پشتیبانی از فایل ها به زبان فارسی

    # نوشتن عنوان گزارش
    report_file.write(" Artwork Report\n")
    report_file.write(f" Time: {time_now.replace('_', ' ')}\n")  # نمایش زمان توی متن گزارش
    report_file.write("=" * 40 + "\n")  # خط جداکننده

    # نوشتن تعداد آثار
    report_file.write(f"Total artworks: {len(gallery.artworks)}\n")

    # نوشتن مجموع قیمت آثار
    report_file.write(f"Total value: {gallery.get_total_value()} Toman\n\n")

    # نوشتن اطلاعات کامل هر اثر هنری
    for index, art in enumerate(gallery.artworks, 1):  # حلقه روی لیست آثار
        report_file.write(f" Artwork {index}:\n")  # شماره‌گذاری آثار
        report_file.write(art.art_info())  # اطلاعات کامل اثر
        report_file.write("\n" + "-" * 30 + "\n")  # خط جداکننده بین آثار


    # بستن فایل گزارش بعد از نوشتن همه چیز
    report_file.close()

    # چاپ پیام موفقیت‌آمیز
    print(f" Report saved as '{report_filename}' successfully.")

except Exception as e:
    # چاپ پیام خطا اگه مشکلی در ذخیره فایل به وجود بیاد
    print(f" Error while saving report: {e}")


#نمونه استفاده:       
gallery = Gallery()
gallery.add_artwork(art1)
gallery.add_artwork(art2)
gallery.save_to_file("my_artworks.txt")
gallery.load_from_file("my_artworks.txt")

#چاپ همه آثار بارگذاری شده
for art in gallery.artworks:
    print("\n",art,"\n")

# گزارش کامل روند انجام پروژه در فایل PDF پیوست شده موجود است.