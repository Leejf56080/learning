from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('learning_logs.urls')),
    path('users/', include("users.urls")), # app_name='users' 自动作为 namespace


    # path('', RedirectView.as_view(url='/users/login/', permanent=False), name='root_redirect'),
]
