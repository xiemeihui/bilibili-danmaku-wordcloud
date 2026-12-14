import requests
import re
import jieba
from wordcloud import WordCloud
import matplotlib.pyplot as plt
# BV号
video = "BV1964y1b7LZ"
#获取请求头---伪装
headers = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/"
                        "537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0"}
#固定的-——找不到，需要直接搜就好——
url =f'https://api.bilibili.com/x/web-interface/view?bvid={video}'
#response请求——将url作为参数
response = requests.get(url,headers = headers).json()

#-----拿 cid----
cid = response["data"]["cid"]   #从返回的 json 里提取 cid

# 拿取弹幕---固定的
danmu_url = f"https://api.bilibili.com/x/v1/dm/list.so?oid={cid}"
danmu_response = requests.get(danmu_url,headers = headers)
danmu_response.encoding = "utf-8"

#----正则表达式----(￣▽￣)--------/(ㄒoㄒ)/
#--提取弹幕
danmu_list = re.findall(r'<d p=".*?">(.*?)</d>',danmu_response.text)
print(f"成功爬到{len(danmu_list)}条弹幕！")

#==================================统计词频==========================
#----创建一个空白列表
wordlist = []
#遍历弹幕分词
for danmu in danmu_list :
    words = jieba.lcut(danmu)
    wordlist += words

#---统计弹幕的词频---次数
wordDict = {}
for word in wordlist :
    if len(word) > 1 :
        if word not in wordDict.keys():
            wordDict[word] = 1
        else:
            wordDict[word] += 1

#============================生成词云图======直接弹出窗口显示==================
#--wordDict 里面是字典，用keys提取出纯文字，用空格链接----
getdanmu = " ".join(wordDict.keys())

#---电脑只认识英文，所以这里在指定字体----
danmu_font = "C:Windows/Fonts/msyh.ttc"

#-------描述想要的图长啥样------
danmucloud = WordCloud(font_path=danmu_font,
                       width = 800 , height = 600,
                       background_color = "pink",
                       max_words = 100).generate(getdanmu)

print(f"拼接后文字长度为{len(getdanmu)}")
#------把画好的图，弹出来----
plt.imshow(danmucloud,interpolation = "bilinear")
plt.axis("off")  #隐藏边缘坐标
plt.show()
print("success!")