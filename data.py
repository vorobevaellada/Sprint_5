#переменные с урлами
#data.py
class Data:
    STAND_URL = "https://stellarburgers.education-services.ru/" #главная страница тестового стенда
    #  https://stellarburgers.nomoreparties.site/ - это старая вая ссылка на главную страницу,больше не работает
    
    REGISTRATION_URL = STAND_URL + "register" # Страница Регистрации

    PASSWORD_RECOVERY = STAND_URL + "forgot-password" # Страница востановление пароля
    
    LOGIN_PAGE_URL = STAND_URL + "login" #сстраница входа, она появляется после успешной регистрации(в тех потдержке сказали по этому адресу заходить)
    
    PROFILE_PAGE_URL = STAND_URL + "profile" # Страница профиля, когда вошли в личный кабинет
    

