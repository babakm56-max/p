#تعریف یک تابع در محیط گیت هاب کد اسپیس
def welcome_user(name) :
  if name:
    print(f"سلام {name}!به دنیای حرفه ای ها خوش آمدی.")
  else:
    print("لطفا نام خود را وارد کنید")
