from django.http import HttpRequest, HttpResponse, HttpResponseRedirect, HttpResponsePermanentRedirect, HttpResponseBadRequest


def index(request: HttpRequest) -> HttpResponse:
    host = request.META["HTTP_HOST"]
    user_agent = request.META["HTTP_USER_AGENT"]
    path = request.path
    
    return HttpResponse(f"""
        <p>Host: {host}</p>
        <p>Path: {path}</p>
        <p>User-agent: {user_agent}</p>
    """)
    
    
def about(request: HttpRequest, name: str, age: int) -> HttpResponse:    
    return HttpResponse(f"""
        <h2>О пользователе</h2>
        <p>Имя: {name}</p>
        <p>Возраст: {age}</p>
    """)
    
    
def contact(request: HttpRequest) -> HttpResponse:
    return HttpResponseRedirect("/about")
    

def details(request: HttpRequest) -> HttpResponse:
    return HttpResponsePermanentRedirect("/")
    

def user(request: HttpRequest, name: str = "Undefined", age: str = "0") -> HttpResponse:
    if not (0 <= int(age) <= 100):
        return HttpResponseBadRequest("Некорректные данные")
        
    return HttpResponse(f"""
        <h2>Имя: {name}</h2>
        <h2>Возраст: {age}</h2>
    """)


def products(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Список товаров")
    
 
def new(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Новые товары")
    

def top(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Популярные товары")
    
    
def agent(request: HttpRequest) -> HttpResponse:
    name = request.GET.get("name", "Undefined")
    age = request.GET.get("age", 0)
    
    return HttpResponse(f"""
        <h2>Имя: {name}</h2>
        <h2>Возраст: {age}</h2>
    """)
    
    
def set(request: HttpRequest) -> HttpResponse:
    username = request.GET.get("username", "Undefined")
    response = HttpResponse(f"Username: {username}")
    response.set_cookie("username", username)
    return response
    

def get(request: HttpRequest) -> HttpResponse:
    username = request.COOKIES["username"]
    return HttpResponse(f"Username: {username}")