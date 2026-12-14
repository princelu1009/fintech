import re,sys
p=sys.argv[1]
s=open(p,encoding='utf-8').read()
s=s.replace("Given the partial lift chart with binwise precision only *(原題附圖 `liftChart03question.png`)*, compute","Given the partial lift chart with binwise precision only, compute",1)
new=r"""![[liftChart03question.png|360]]

> [!success]- 答案：[0.40 0.65]
> 每個 bin 樣本數相同（設為 $n$），bin precision 為 80%, 50%, 30%, 25%, 15%, 0%…
> 全部正例 $P=(0.8+0.5+0.3+0.25+0.15)n=2n$
> - bin 1：$\frac{0.8n}{2n}=0.40$
> - bin 2：$\frac{(0.8+0.5)n}{2n}=0.65$

> [!abstract]- 詳細推導
> **1. 為什麼可以直接用百分比：** lift chart 每個 bin 的樣本數一樣多（設為 $n$），所以 bin $k$ 的正例數 = precision$_k\times n$。$n$ 最後會約掉，不用知道確切數字。
>
> **2. 每個 bin 的正例數：**
>
> | bin | 1 | 2 | 3 | 4 | 5 | 6～10 |
> |---|---|---|---|---|---|---|
> | precision | 0.80 | 0.50 | 0.30 | 0.25 | 0.15 | 0 |
> | 正例數 | 0.8n | 0.5n | 0.3n | 0.25n | 0.15n | 0 |
> | 累積正例 | 0.8n | 1.3n | 1.6n | 1.85n | 2.0n | 2.0n |
> | cumulated recall | **0.40** | **0.65** | 0.80 | 0.925 | 1 | 1 |
>
> **3. 全部正例：** $P=2.0n$。cumulated recall = 累積正例 ÷ $P$。
>
> **4. 驗算：** 若 $n=100$（共 1000 筆），正例 200 個：bin 1 有 80 個 → 80/200 = 0.40；bin 1+2 有 130 個 → 130/200 = 0.65 ✓
>
> **常見錯誤：** 直接把 precision 累加（0.8、1.3）當答案。recall 的分母是**全部正例**，所以一定要先把所有 bin 加總得到 $P$。"""
s,k=re.subn(r"> \[!warning\] 原頁面圖片沒有一起存下來.*?\n\n> \[!abstract\]- 詳細推導（以假設數字示範作法）.*?(?=\n\n### )",lambda m:new,s,count=1,flags=re.S)
assert k==1
open(p,'w',encoding='utf-8').write(s)
print('ok')
