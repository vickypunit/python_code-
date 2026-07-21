from captcha.image import ImageCaptcha
import random
import string
def get_random_code():
    all_chars=string.ascii_letters+string.digits
    length=random.randint(5,7)
    random_code="".join(random.sample(all_chars,length))
    return random_code
img=ImageCaptcha()
#code to generate random charecter
code=get_random_code()
print(code)
img.write(code,"captcha.png")
print("Captcha image generated successfully")