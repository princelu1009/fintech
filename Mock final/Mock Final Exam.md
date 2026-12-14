---
tags: [mock-final, DCPR, fintech]
---
# 模擬期末考（Mock Final）

> [!info] 作答說明
> - 範圍：Performance index、PCA、MLP、Portfolio optimization、Sharpe ratio、Stock
> - 共 6 大題、20 小題，滿分 100 分，建議作答時間 120 分鐘
> - 分數請寫**最簡分數**；小數題依題目指定位數四捨五入
> - 閾值規則：likelihood $\ge\theta$ 判為 positive
> - 可以用計算機。答案與詳解在另一個檔案 [[Mock Final Solutions]]，先寫完再對答案

---

## Part A. Performance index（30 分） ✅ 1214
> [!done] 1214 已完成 Part A；錯題：A2（Accuracy、F-measure）、A4（auROC）、A5、A6、A7。

### A1. ASR error rates（5 分）
- Groundtruth：我 想 去 Taipei 玩
- Prediction：我 想 去 台北 玩

（Groundtruth 的詞以空白分隔。）計算 WER、CER、MER（最簡分數）。

### ==🔴A2. PIs from a confusion matrix（6 分）==
> [!failure] 錯：Accuracy、F-measure

| | 預測 + | 預測 − |
|---|---|---|
| 真實 + | 40 | 10 |
| 真實 − | 20 | 930 |

計算 Accuracy、TPR、TNR、FPR、FNR、Precision、F-measure（最簡分數）。

### A3. Cost-sensitive classification（5 分）

| Groundtruth | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
|---|---|---|---|---|---|---|---|---|
| Likelihood | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |

Cost $f(\alpha)$ = FPC + $\alpha\cdot$FNC（FPC、FNC 為 FP、FN 的個數）。
1. $\alpha=1$ 時，最佳 $\theta$ 的範圍與最小 cost？
2. $\alpha=3$ 時，最佳 $\theta$ 的範圍與最小 cost？
3. 用一句話解釋 $\alpha$ 變大時最佳 $\theta$ 往哪個方向移動，以及為什麼。

### ==🔴A4. PRC / ROC / auROC（8 分）==
> [!failure] 錯：auROC（第 4 小題）

| Groundtruth | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 |
|---|---|---|---|---|---|---|---|---|
| Likelihood | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |

1. 列出 $\theta = 10, 20, \dots, 80$ 時的 TP、FP、Precision、Recall、FPR。
2. 寫出 PRC 上所有的點（recall, precision），並說明左右端點是否符合理論值。
3. 寫出 ROC 的路徑點（FPR, TPR）。
4. 用兩種方法（面積、配對計數）求 auROC。

### ==🔴A5. Ties in ROC（2 分）==
某 ROC 圖中，FPR 每格 25%、TPR 每格 50%。曲線中有一段直接從 (25%, 50%) 斜線連到 (75%, 100%)。請問 $N$、$P$ 各是多少？這段斜線代表什麼？

### ==🔴A6. Lift chart（2 分）==
10 個 bin（每 bin 樣本數相同），binwise precision 依序為 0.9, 0.6, 0.3, 0.1, 0.1, 0, 0, 0, 0, 0。
1. 求前 3 個 bin 的 cumulated recall（格式 [a b c]，兩位小數）。
2. 若 $2N = 3P$，random-guess 分類器的 bin precision 與 cumulated recall 各是多少？

### ==🔴A7. Mean average precision（2 分）==
Result 1：n y y；Result 2：y n n。若 mAP@3 $= p/q$（最簡分數），求 $p+q$。

---

## Part B. PCA（16 分）

### B1. PCA computation（10 分）
$$X=\begin{bmatrix}2&5&4&5&1&1\\3&6&-1&3&-1&2\end{bmatrix}$$
1. 求 scatter matrix $S$。
2. 投影到第一主成分後的 total variance（max）是多少？
3. 投影到第二主成分後的 total variance（min）是多少？
4. 若第一主成分是單位向量 $[a, b]^T$（取 $a>0$），求 $a+b$（四位小數）。
5. 用 total least-squares 找最佳擬合直線，所有點到直線的垂直距離平方和是多少？
6. 若共變異矩陣 $C$ 以 $n-1$ 為分母，$5C$ 第一列的和是多少？

### B2. Projection（2 分）
$\mathbf x=[3,4]^T$，$\mathbf y=[10,5]^T$。求 $\mathbf y$ 投影到 $\mathbf x$ 的 scalar projection 與 vector projection。

### B3. PCA properties（4 分）
下列敘述何者正確？
1. PCA 需要類別標籤才能計算主成分。
2. 用 scatter matrix 或 covariance matrix 算出的主成分方向完全相同。
3. 若沒有先減去平均，第一主成分會被拉向「原點指向資料中心」的方向。
4. k-means clustering 和 PCA 一樣是降低資料維度的方法。
5. Total least-squares 最佳超平面的法向量，是最小特徵值對應的特徵向量。

---

## Part C. MLP（12 分）

### C1. Minimum MLP configuration（4 分）
輸入為 $[0,1]\times[0,1]$ 的 2D 點，輸出為二元類別。用 $m\times n\times p$（或 $m\times n\times k\times p$）格式寫出最小的 MLP：
1. 正類別區域是正方形內部的一個三角形（3 條邊都在正方形內部）。
2. 正類別區域是兩個互不相連的三角形（每個三角形的 3 條邊都在正方形內部，彼此不共用邊）。

### C2. Weights for XNOR（5 分）
2-2-1 MLP，$x_3, x_4$ 為隱藏神經元，$x_5$ 為輸出，全部使用 step function（輸出 0 或 1），神經元上的數字是從 net input 減掉的閾值：
$$x_3=step(w_{13}x_1+w_{23}x_2-\theta_3),\quad x_4=step(w_{14}x_1+w_{24}x_2-\theta_4),\quad x_5=step(w_{35}x_3+w_{45}x_4-\theta_5)$$
已知 $\theta_3=\theta_4=-1$，$\theta_5=1.5$，$w_{35}=w_{45}=1$，$w_{24}=2$。
決策邊界是兩條平行線 $x_2=x_1+0.5$ 與 $x_2=x_1-0.5$，**兩線之間的帶狀區域**輸出 1（因此 (0,0)、(1,1) → 1；(0,1)、(1,0) → 0）。
1. 輸出層做的是 AND 還是 OR？
2. 求 $w_{13}$、$w_{23}$、$w_{14}$。
3. 列出 4 個輸入的真值表驗證。

### C3. About MLPs（3 分）
下列敘述何者正確？
1. 只有一個隱藏層的 MLP 可以組出任意凸多邊形的決策區域。
2. 梯度消失主要是網路很「深」時才會出現的問題。
3. Step function 可以直接搭配 gradient descent 訓練 MLP。
4. Back-propagation 用連鎖律計算每個權重的梯度。
5. 單一個 perceptron（沒有隱藏層）就可以解 XOR。

---

## Part D. Portfolio optimization（20 分）

Asset 1：$\mu_1=0.1,\ \sigma_1=0.2$；Asset 2：$\mu_2=0.2,\ \sigma_2=0.4$。（四位小數）

### D1. No correlation（6 分）
$\rho_{12}=0$。
1. $w_1=0.5$ 時的 $[\mu,\sigma]$？
2. $\sigma^2=a\mu^2+b\mu+c$，求 $[a,b,c]$。
3. 最小變異數組合的 $[\mu,\sigma,w_1]$？

### D2. Minimum variance with $\rho=0.25$（4 分）
求最小變異數組合的 $w_1$、$w_2$、$\mu$、$\sigma$。

### D3. Perfect correlation（5 分）
1. $\rho=-1$ 時，讓風險為 0 的權重與此時的 $\mu$？
2. $\rho=1$ 且允許放空時，讓風險為 0 的權重與此時的 $\mu$？
3. $\rho=1$ 與 $\rho=-1$ 時，效率前緣（$\mu$ 對 $\sigma$）的斜率各是多少？（兩位小數）

### D4. Concepts（5 分）
1. 用 Lagrange multiplier 推導兩資產最小變異數權重 $w_1^*$（用 $\sigma_1,\sigma_2,\sigma_{12}$ 表示）。
2. 在 $(\sigma,\mu)$ 平面上，$|\rho|<1$、$\rho=1$、$\rho=-1$ 的效率前緣各是什麼形狀？在 $(\sigma^2,\mu)$ 平面上呢？
3. 下列哪些是 PO 常用的目標函數？(a) $\min \mathbf w^T\Sigma\mathbf w$ (b) $\max \boldsymbol\mu^T\mathbf w$ (c) $\min \mu^2+\sigma^2$ (d) $\max \frac{\mu-\mu_0}{\sigma}$ (e) $\max \mu-\beta\sigma,\ \beta>0$

---

## Part E. Sharpe ratio（10 分）

### E1. Computation（7 分）
一支股票過去 5 天的股價為 [10 12 11 13 14]，無風險年報酬率 2%。標準差用 $n-1$，一年 252 個交易日。求年化 Sharpe ratio（三位小數），並寫出日報酬、平均、標準差、日 Sharpe。

### E2. Annualization（3 分）
1. 為什麼日 Sharpe ratio 年化時是乘 $\sqrt N$ 而不是 $N$？
2. 若日 Sharpe ratio 為 0.1，年化（$N=252$）約為多少？（三位小數）

---

## Part F. Stock（12 分）

### F1. 除權息參考價（3 分）
股價 92 元，配發 2 元現金股利和 5 元股票股利，求除權息後的參考價，並驗算財富不變。

### F2. 基本面指標（6 分）
公司 B：共發行 20 萬股，股價 60 元；總資產 2000 萬元，其中負債 500 萬元；稅後淨利 300 萬元；每股發放現金股利 3 元。
求股本、市值、EPS、ROA、ROE、PER、PBR、現金殖利率，並用 PBR = PER × ROE 驗算。

### F3. IRR vs. 簡單加總（3 分）
以 100 元買進一股，第 1 年底領現金股利 8 元，第 2 年底再領 8 元並以 100 元賣出。
1. 用「資本利得 + 股息總和 ÷ 期初投入」再年化（方法 A），年化報酬率是多少？（兩位小數 %）
2. 真正的 IRR 是多少？
3. 哪一個比較準確？為什麼？還原股價的作法對應哪一個？
