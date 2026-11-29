import requests, json, os, time
from geeked import Geeked

# 机场的地址
url = os.environ.get('https://32isifj1jk.834928.xyz/uuid/auth/login')
# 配置用户名（一般是邮箱）

config = os.environ.get('CONFIG')
# server酱
SCKEY = os.environ.get('SCKEY')


def sign(order, user, pwd):
    session = requests.session()
    header = {
        'origin': url,
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                      '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    try:
        print(f'===账号{order}进行登录...===')
        data = {'email': user, 'passwd': pwd}
        res = session.post(url=login_url, headers=header, data=data).text
        print(res)
        response = json.loads(res)

        if response.get('ret') != 1:
            print(f'登录失败: {response.get("msg")}')
            push('机场签到失败', f'登录失败：{response.get("msg")}')
            return

        res2 = session.post(url=check_url, headers=header).text
        result = json.loads(res2)
        print(result)
                # 进行推送
                if SCKEY != '':
                        push_url = 'https://sctapi.ftqq.com/{}.send?title=机场签到&desp={}'.format(SCKEY, content)
                        requests.post(url=push_url)
                        print('推送成功')
        except Exception as ex:
                content = '签到失败'
                print(content)
                print("出现如下异常%s"%ex)
                if SCKEY != '':
                        push_url = 'https://sctapi.ftqq.com/{}.send?title=机场签到&desp={}'.format(SCKEY, content)
                        requests.post(url=push_url)
                        print('推送成功')
        print('===账号{order}签到结束===\n'.format(order=order))
if __name__ == '__main__':
        configs = config.splitlines()
        if len(configs) %2 != 0 or len(configs) == 0:
                print('配置文件格式错误')
                exit()
        user_quantity = len(configs)
        user_quantity = user_quantity // 2
        for i in range(user_quantity):
                user = configs[i*2]
                pwd = configs[i*2+1]
                sign(i,user,pwd)
