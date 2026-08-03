from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

def register(request):
    if request.method != 'POST':
        # 空白注册表单
        form = UserCreationForm()
    else:
        # 接收提交的数据
        form = UserCreationForm(data=request.POST)

        if form.is_valid():
            # 保存新用户
            new_user = form.save()
            # 注册后自动登录
            login(request, new_user)
            # 跳转首页
            return redirect('learning_logs:index')

        
    # 传递表单到模板
    context = {'form': form}
    # 修正模板路径为 users/register.html
    return render(request, 'registration/register.html', context)
