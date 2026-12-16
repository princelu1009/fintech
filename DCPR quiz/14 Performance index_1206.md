---
tags: [DCPR, quiz, performance-index, ROC]
---
# Performance index

> [!info]- 本章觀念整理
> **1. 編輯距離（Levenshtein distance）**
> 把預測改成正解所需的最少操作數：替換 S、刪除 D、插入 I。
> $$\text{ER}=\frac{S+D+I}{N_{\text{正解}}}$$
> 分母永遠是**正解**的單位數，所以錯誤率可能 > 1。WER、CER、MER 只差在「單位」怎麼切。
>
> **2. Confusion matrix 與各種比率**
>
> | | 預測 + | 預測 − |
> |---|---|---|
> | 真實 +（共 P） | TP | FN |
> | 真實 −（共 N） | FP | TN |
>
> - 以「真實」為分母（橫列）：TPR = recall = TP/P，FNR = FN/P = 1−TPR；FPR = FP/N，TNR = TN/N = 1−FPR
> - 以「預測」為分母（直行）：precision = TP/(TP+FP)
> - F-measure 是 precision 與 recall 的調和平均：$F=\frac{2PR}{P+R}=\frac{2TP}{2TP+FP+FN}$
>
> **3. 閾值 θ 掃描**
> 規則：likelihood ≥ θ 判 +。θ 由小到大掃過每個樣本分數：
> - θ 最小：全部判 +，TP=P、FP=N
> - θ 每跨過一個樣本，該樣本從「判 +」變成「判 −」：正例 → TP−1（FN+1），負例 → FP−1（TN+1）
> - θ 最大：全部判 −，TP=FP=0
>
> 所以 TP、FP 都隨 θ 不增；凡是分母固定（P 或 N）的比率都單調，precision 分母會變，所以會跳動。
>
> **4. 三種曲線**
>
> | 曲線 | x | y | 好的分類器 |
> |---|---|---|---|
> | ROC | FPR | TPR | 靠左上，auROC 接近 1 |
> | DET | FPR | FNR | 靠左下 |
> | PRC | recall | precision | 靠右上 |
>
> auROC = 隨機抽一個正例和一個負例，正例分數較高的機率（Mann–Whitney U）。

> [!note] 名詞
> - WER（word error rate）：以詞為單位的編輯距離 ÷ 正解詞數
> - CER（character error rate）：以字元為單位（英文字母也逐字計算）
> - MER（mixed error rate）：中文以「字」、英文以「詞」為單位
> - 以下閾值規則：likelihood $\ge\theta$ 判為 positive

### Q1. Performance indices of ASR
- Groundtruth: 豆腐 是 我 最 喜歡 的 食物
- Prediction: Tofu 是 我 最 喜歡 的 師父

Compute WER, CER, MER (simplest fractions).

> [!success]- 答案：WER = 2/7、CER = 3/5、MER = 2/5
> - WER：7 個詞，「豆腐→Tofu」「食物→師父」2 個替換 → $2/7$
> - CER：正解 10 個字；預測為 T,o,f,u,是,我,最,喜,歡,的,師,父。「豆腐」→「Tofu」= 2 替換 + 2 插入 = 4，「食物→師父」= 2 → $6/10 = 3/5$
> - MER：預測單位為 Tofu,是,我,最,喜,歡,的,師,父。「豆腐→Tofu」= 1 替換 + 1 刪除 = 2，加上 2 → $4/10 = 2/5$

> [!abstract]- 詳細推導
> **WER（以詞為單位）**
> ```
> 正解：豆腐 | 是 | 我 | 最 | 喜歡 | 的 | 食物
> 預測：Tofu | 是 | 我 | 最 | 喜歡 | 的 | 師父
>        S                              S
> ```
> $N=7$，$S=2$，WER $=2/7$。
>
> **CER（每個中文字、每個英文字母都是一個單位）**
> - 正解：豆 腐 是 我 最 喜 歡 的 食 物 → $N=10$
> - 預測：T o f u 是 我 最 喜 歡 的 師 父 → 12 個單位
> ```
> 正解：豆 腐 *  *  | 是 我 最 喜 歡 的 | 食 物
> 預測：T  o  f  u  | 是 我 最 喜 歡 的 | 師 父
>       S  S  I  I                       S  S
> ```
> 「豆腐」2 個字要變成 4 個字母，最少是 2 替換 + 2 插入。總共 $S=4,\ I=2$，CER $=6/10=3/5$。
>
> **MER（中文以字、英文以詞）**
> - 正解：豆 腐 是 我 最 喜 歡 的 食 物 → $N=10$
> - 預測：Tofu 是 我 最 喜 歡 的 師 父 → 9 個單位
> ```
> 正解：豆   腐 | 是 我 最 喜 歡 的 | 食 物
> 預測：Tofu *  | 是 我 最 喜 歡 的 | 師 父
>       S    D                       S  S
> ```
> $S=3,\ D=1$，MER $=4/10=2/5$。
>
> **觀察：** 同一個預測，切的單位不同，錯誤率差很多。中英混雜時 MER 最公平：CER 會把一個英文詞拆成很多字母而放大錯誤。

### ==🔴Q2. Performance indices of ASR==
- Groundtruth: Typhoon 不 要 來 台灣
- Prediction: 颱風 不 要 來 臺灣

> [!success]- 答案：WER = 2/5、CER = 2/3、MER = 1/2
> - WER：5 個詞，Typhoon→颱風、台灣→臺灣 2 個替換 → $2/5$
> - CER：正解 T,y,p,h,o,o,n,不,要,來,台,灣 = 12；Typhoon（7）→颱風（2）= 2 替換 + 5 刪除 = 7，台→臺 = 1 → $8/12 = 2/3$
> - MER：正解單位 Typhoon,不,要,來,台,灣 = 6；Typhoon→颱,風 = 1 替換 + 1 插入 = 2，台→臺 = 1 → $3/6 = 1/2$

> [!abstract]- 詳細推導
> **WER：** 正解詞 Typhoon / 不 / 要 / 來 / 台灣（$N=5$），預測 颱風 / 不 / 要 / 來 / 臺灣。Typhoon→颱風、台灣→臺灣 兩個替換，WER $=2/5$。
>
> **CER：** 正解 T y p h o o n 不 要 來 台 灣（$N=12$），預測 颱 風 不 要 來 臺 灣（7 個）。
> ```
> 正解：T  y  p  h  o  o  n | 不 要 來 | 台 灣
> 預測：颱 風 *  *  *  *  * | 不 要 來 | 臺 灣
>       S  S  D  D  D  D  D             S
> ```
> 7 個字母對 2 個字：2 替換 + 5 刪除 = 7，加上 台→臺 1 個，共 8，CER $=8/12=2/3$。
>
> **MER：** 正解 Typhoon 不 要 來 台 灣（$N=6$），預測 颱 風 不 要 來 臺 灣（7 個）。
> ```
> 正解：Typhoon * | 不 要 來 | 台 灣
> 預測：颱      風 | 不 要 來 | 臺 灣
>       S       I             S
> ```
> 共 3，MER $=3/6=1/2$。
>
> **注意：** 「台」和「臺」意思一樣，但字元不同，自動評分仍算錯。實務上會先做文字正規化（繁簡、異體字統一）再算錯誤率。

### ==🔴Q3. Cost-sensitive classification==

| Groundtruth | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
|---|---|---|---|---|---|---|---|
| Likelihood | 3 | 4 | 5 | 6 | 7 | 8 | 9 |

1. With cost $f(\alpha)$ = FPC + $\alpha$·FNC, plot the cost function w.r.t. $\theta$ when $\alpha$ is 1 and 3.
2. Best $\theta$ and cost when $\alpha=1$?
3. Best $\theta$ and cost when $\alpha=3$?

> [!success]- 答案
>
> | $\theta$ 範圍 | FPC | FNC | cost (α=1) | cost (α=3) |
> |---|---|---|---|---|
> | $\theta\le3$ | 4 | 0 | 4 | 4 |
> | $3<\theta\le4$ | 3 | 0 | **3** | **3** |
> | $4<\theta\le5$ | 3 | 1 | 4 | 6 |
> | $5<\theta\le6$ | 2 | 1 | 3 | 5 |
> | $6<\theta\le7$ | 2 | 2 | 4 | 8 |
> | $7<\theta\le8$ | 1 | 2 | 3 | 7 |
> | $8<\theta\le9$ | 0 | 2 | **2** | 6 |
> | $\theta>9$ | 0 | 3 | 3 | 9 |
>
> 1. 畫圖：橫軸 $\theta$，縱軸 cost，是上表的階梯函數。
> 2. $\alpha=1$：最佳 $\theta \in (8, 9]$，cost = **2**。
> 3. $\alpha=3$：最佳 $\theta \in (3, 4]$，cost = **3**。漏判（FN）代價變高，所以閾值往下調，寧可多判 positive。

> [!abstract]- 詳細推導
> 這裡 FPC、FNC 指 FP、FN 的**個數**（每個錯誤成本 1），$\alpha$ 是 FN 相對於 FP 的權重。P = 3（分數 4, 6, 9），N = 4（分數 3, 5, 7, 8）。
>
> **掃描方法：** θ 每跨過一個樣本分數，該樣本就從「判 +」變成「判 −」：
> - 跨過負例 → FP −1（cost 下降 1）
> - 跨過正例 → FN +1（cost 上升 α）
>
> | θ 跨過 | 樣本 | FP | FN | α=1 | α=3 |
> |---|---|---|---|---|---|
> | （起點 θ ≤ 3） | | 4 | 0 | 4 | 4 |
> | 3 | 負 | 3 | 0 | 3 | 3 |
> | 4 | 正 | 3 | 1 | 4 | 6 |
> | 5 | 負 | 2 | 1 | 3 | 5 |
> | 6 | 正 | 2 | 2 | 4 | 8 |
> | 7 | 負 | 1 | 2 | 3 | 7 |
> | 8 | 負 | 0 | 2 | 2 | 6 |
> | 9 | 正 | 0 | 3 | 3 | 9 |
>
> 每一列代表 θ 落在「這個分數」和「下一個分數」之間（例如跨過 3 之後是 $3<\theta\le4$）。
>
> **α = 1：** 最小 cost = 2，在跨過 8 之後、還沒跨過 9，即 $8<\theta\le9$。只把最高分的 9 判成 +，2 個正例（4, 6）被漏掉。
>
> **α = 3：** 漏一個正例要付 3，代價很高，所以最好的 θ 是 $3<\theta\le4$：所有正例都抓到（FN=0），只有 3 個 FP，cost = 3。
>
> **結論：** α 越大，最佳閾值越低（寧可錯殺也不放過）。醫療篩檢、詐騙偵測就是 α 大的例子。

### ==🔴Q4. End points of ROC, DET, PRC==
With $N$ negative and $P$ positive samples, what are the coordinates of the two end points (ordered by X) of:
- ROC (y=TPR vs. x=FPR)
- DET (y=FNR vs. x=FPR)
- PRC (y=precision vs. x=recall), where the sample with the biggest likelihood is positive.
- PRC, where the sample with the biggest likelihood is negative.

(If an end point has 0/0, adopt the next/previous non-NaN point.)

> [!success]- 答案
> - ROC：$(0,0)$、$(1,1)$
> - DET：$(0,1)$、$(1,0)$
> - PRC（最高分是正例）：$\left(\frac1P,\ 1\right)$、$\left(1,\ \frac{P}{P+N}\right)$
> - PRC（最高分是負例）：$(0,\ 0)$、$\left(1,\ \frac{P}{P+N}\right)$
>
> 說明：閾值高於所有樣本時沒有預測 positive，precision = 0/0 不能畫，所以改取「只有最高分一筆被判 positive」的點：若它是正例，recall = 1/P、precision = 1；若是負例，recall = 0、precision = 0。閾值最低時全部判 positive，recall = 1、precision = P/(P+N)。

> [!abstract]- 詳細推導
> 曲線的兩個端點就是 θ 的兩個極端：
>
> | | θ 比所有分數都大（全判 −） | θ 比所有分數都小（全判 +） |
> |---|---|---|
> | TP, FP | 0, 0 | P, N |
> | TPR = TP/P | 0 | 1 |
> | FPR = FP/N | 0 | 1 |
> | FNR = 1 − TPR | 1 | 0 |
> | recall | 0 | 1 |
> | precision = TP/(TP+FP) | 0/0（NaN） | P/(P+N) |
>
> **ROC（x=FPR, y=TPR）：** $(0,0)$ 到 $(1,1)$。
>
> **DET（x=FPR, y=FNR）：** $(0,1)$ 到 $(1,0)$。
>
> **PRC（x=recall, y=precision）：** 右端點 $(1,\ \frac{P}{P+N})$，precision 等於正例比例。左端點是 0/0，要改用「下一個點」，也就是 θ 往下移，剛好只讓最高分的那一筆判 +：
> - 最高分是正例：TP=1、FP=0 → recall $=\frac1P$，precision $=\frac11=1$ → $(\frac1P,\ 1)$
> - 最高分是負例：TP=0、FP=1 → recall $=0$，precision $=\frac01=0$ → $(0,\ 0)$
>
> **觀察：** PRC 右端點的高度 $\frac{P}{P+N}$ 就是隨機猜測的 precision，所以 PRC 的基準線會隨資料不平衡程度改變；ROC 的基準線則永遠是對角線。

### ==🔴Q5. Properties of ROC, DET, PRC==
Types: Increasing ($x<y \Rightarrow f(x)\le f(y)$), Decreasing, Monotonically increasing ($<$), Monotonically decreasing, None. Give the type of:
1. FPR vs. $\theta$ 2. FNR vs. $\theta$ 3. Precision vs. $\theta$ 4. Recall vs. $\theta$ 5. DET (FNR vs. FPR) 6. ROC (TPR vs. FPR) 7. PRC (precision vs. recall)

> [!success]- 答案
> 1. FPR vs. θ：Decreasing（θ 變大，判 positive 的變少，FPR 不增，但可能持平）
> 2. FNR vs. θ：Increasing
> 3. Precision vs. θ：None（會上下跳動）
> 4. Recall vs. θ：Decreasing
> 5. DET：Decreasing
> 6. ROC：Increasing
> 7. PRC：None
>
> 都只是「不嚴格」的遞增/遞減，因為閾值落在兩個樣本之間時數值不變，曲線會有水平或垂直段。

> [!abstract]- 詳細推導
> θ 變大時，判 + 的樣本只會變少：TP、FP 不增，FN、TN 不減。
>
> 1. **FPR = FP/N：** 分母 N 固定，分子 FP 不增 → Decreasing。跨過正例時 FP 不變，所以會持平，不是嚴格遞減。
> 2. **FNR = FN/P：** 分母 P 固定，FN 不減 → Increasing。跨過負例時持平。
> 3. **Precision = TP/(TP+FP)：** 分子分母都會變。跨過負例：分母少 1 → precision 上升；跨過正例：分子分母都少 1 → precision 下降（若原本 < 1）。所以會上下跳 → None。Q14 的 precision 就是 3/7 → 1/2 → 3/5 → 1/2 → 2/3 → 1/2 → 1。
> 4. **Recall = TP/P：** 分母固定，TP 不增 → Decreasing。
> 5. **DET：** θ 變大時 FPR 不增、FNR 不減，兩者朝相反方向移動，所以 FNR 對 FPR 是 Decreasing。
> 6. **ROC：** θ 變大時 FPR、TPR 都不增，兩者朝相同方向移動 → Increasing。
> 7. **PRC：** recall 單調，但 precision 不單調 → None。
>
> **一句話記：** 分母是 P 或 N（固定）的比率都單調；分母會變的 precision 就不單調。

### Q6. Properties of ROC, DET, PRC
In a ROC plot, usually the waveform is stairwise. If you see a ROC curve with a slope, what can you conclude?

![[detRocPlotWithSlope01.png|360]]

> [!success]- 答案
> 有**正例與負例的 likelihood 相同（ties）**。閾值跨過這個分數時，TP 和 FP 同時增加，所以曲線出現斜線而不是一格一格的階梯。
> - 圖中：FPR 每格 20%（N=5）、TPR 每格 33.3%（P=3）。(20%, 33.3%)→(40%, 66.7%) 的斜線代表有 1 個正例和 1 個負例的 likelihood 相同。

> [!abstract]- 詳細推導
> **為什麼正常是階梯：** θ 每次只跨過一個樣本。
> - 跨過正例：TPR 改變 $\frac1P$，FPR 不變 → **垂直**一格
> - 跨過負例：FPR 改變 $\frac1N$，TPR 不變 → **水平**一格
>
> **為什麼會出現斜線：** 如果有一個正例和一個負例的分數相同，θ 跨過這個分數時兩者**同時**改變判定，TPR 和 FPR 一起跳，畫出來就是斜線，沒有「先走哪一格」的問題。
>
> **讀圖：** FPR 每格 20% → $N=\frac{1}{0.2}=5$；TPR 每格 33.3% → $P=3$。
> 從 (20%, 33.3%) 到 (40%, 66.7%)：FPR +1 格、TPR +1 格，表示 1 個負例和 1 個正例同分。
> 若斜線跨 2 格 FPR、1 格 TPR，就代表 2 個負例和 1 個正例同分，以此類推。
>
> **對 auROC 的影響：** 同分的配對在 auROC 裡算 0.5（斜線下的面積是梯形），剛好是「一半贏一半輸」。

### ==🔴Q7. PIs from confusion matrices==
Compute the following from the given confusion matrix: Accuracy, TPR, TNR, FPR, FNR, Precision, F-measure (simplest fractions).

![[confusionMatrix.png|240]]

> [!success]- 答案（TP=30、FN=10、FP=20、TN=940，共 1000）
> - Accuracy $= \frac{30+940}{1000} = \frac{97}{100}$
> - TPR（recall）$= \frac{30}{30+10} = \frac{3}{4}$
> - TNR $= \frac{940}{940+20} = \frac{47}{48}$
> - FPR $= \frac{20}{960} = \frac{1}{48}$
> - FNR $= \frac{10}{40} = \frac{1}{4}$
> - Precision $= \frac{30}{30+20} = \frac{3}{5}$
> - F-measure $= \frac{2TP}{2TP+FP+FN} = \frac{60}{90} = \frac{2}{3}$
>
> 註：題目把 FPR 寫成「miss rate」，但 miss rate 通常指 FNR，FPR 應為 false alarm rate。

> [!abstract]- 詳細推導
> **先讀矩陣：** P = TP + FN = 40，N = FP + TN = 960，總共 1000。正例只佔 4%，是不平衡資料。
>
> | 指標 | 分母 | 計算 | 約分 |
> |---|---|---|---|
> | Accuracy | 全部 | $\frac{30+940}{1000}=\frac{970}{1000}$ | $\frac{97}{100}$ |
> | TPR | P = 40 | $\frac{30}{40}$ | $\frac34$ |
> | FNR | P = 40 | $\frac{10}{40}$ | $\frac14$ |
> | TNR | N = 960 | $\frac{940}{960}$ | $\frac{47}{48}$ |
> | FPR | N = 960 | $\frac{20}{960}$ | $\frac{1}{48}$ |
> | Precision | 預測 + = 50 | $\frac{30}{50}$ | $\frac35$ |
>
> **F-measure：**
> $$F=\frac{2\cdot\frac35\cdot\frac34}{\frac35+\frac34}=\frac{\frac{18}{20}}{\frac{27}{20}}=\frac{18}{27}=\frac23$$
> 用計數公式驗算：$\frac{2(30)}{2(30)+20+10}=\frac{60}{90}=\frac23$ ✓
>
> **驗算：** TPR + FNR = 1，TNR + FPR = 1 ✓
>
> **觀察：** Accuracy 97% 看起來很好，但 precision 只有 60%、recall 75%。原因是 TN = 940 佔了絕大多數，把 accuracy 撐高了（呼應 Q8）。

### Q8. Performance indices for imbalanced datasets
Which are more suitable for evaluating a classifier for imbalanced datasets?
1. RMSE 2. auROC 3. auPRC 4. Accuracy 5. F-measure 6. Coefficient of $R^2$

> [!success]- 答案：3, 5（2 次之）
> - auPRC、F-measure 都聚焦在少數類別（positive）的 precision 與 recall，最適合不平衡資料。
> - auROC 也常用，但負例很多時 FPR 變化很小，會顯得過度樂觀，所以不如 auPRC。
> - Accuracy 會被多數類別主導（全猜負例也有 99%）；RMSE、$R^2$ 是回歸指標。

> [!abstract]- 詳細推導
> **用 Q7 的數字當例子**（P=40、N=960）：
> - 全猜負例的笨分類器：accuracy $=\frac{960}{1000}=96\%$，幾乎和 Q7 的 97% 一樣，但它一個正例都沒抓到。所以 accuracy 不適合 ✗
> - 同一個笨分類器：recall = 0，F-measure = 0，一眼就看出很差 ✓
>
> **auROC 為什麼較樂觀：** FPR 的分母是 N = 960。FP 從 20 增加到 100，FPR 只從 2% 變成 10%，ROC 曲線幾乎不動；但 precision 會從 $\frac{30}{50}=60\%$ 掉到 $\frac{30}{130}=23\%$。PRC 對 FP 的增加敏感得多，所以 auPRC 更能反映少數類別的表現。
>
> **RMSE、$R^2$：** 用來衡量連續數值的預測誤差（回歸），不是分類指標 ✗

### ==🔴Q9. Lift chart: Compute cumulated recall from binwise precision==
Given the partial lift chart with binwise precision only, compute the heights of the first 2 bins of its cumulated recall curve. (Format [a b], two decimals.)

![[liftChart03question.png|360]]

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
> **常見錯誤：** 直接把 precision 累加（0.8、1.3）當答案。recall 的分母是**全部正例**，所以一定要先把所有 bin 加總得到 $P$。

### ==🔴Q10. Lift chart of a perfect binary classifier==
Plot the lift chart of a perfect binary classifier when P=335 and N=665, with 10 bins.

> [!success]- 答案
> 共 1000 筆，每個 bin 100 筆；完美分類器把 335 個正例全部排在最前面。
>
> | bin | 1 | 2 | 3 | 4 | 5–10 |
> |---|---|---|---|---|---|
> | bin precision | 1 | 1 | 1 | 0.35 | 0 |
> | cumulated recall | 0.2985 | 0.5970 | 0.8955 | 1 | 1 |
>
> （100/335 = 0.2985，200/335 = 0.5970，300/335 = 0.8955）

> [!abstract]- 詳細推導
> **Lift chart 的作法：** 依 likelihood 由高到低排序，切成 10 個等大的 bin，每個 bin 100 筆。
>
> **完美分類器：** 所有正例分數都比負例高，所以前 335 名全是正例：
> - bin 1～3：第 1～300 名，全是正例 → precision = $\frac{100}{100}=1$
> - bin 4：第 301～400 名，前 35 筆是正例（第 301～335 名）→ precision = $\frac{35}{100}=0.35$
> - bin 5～10：全是負例 → precision = 0
>
> **cumulated recall** = 累積正例數 / 335：
>
> | bin | 累積正例 | cumulated recall |
> |---|---|---|
> | 1 | 100 | 100/335 = 0.2985 |
> | 2 | 200 | 200/335 = 0.5970 |
> | 3 | 300 | 300/335 = 0.8955 |
> | 4 | 335 | 1 |
> | 5～10 | 335 | 1 |
>
> **圖形：** cumulated recall 以最陡的斜率衝到 1 之後保持水平，是 lift chart 的上限。

### ==🔴Q11. Lift chart of a random-guess binary classifier==
Plot the ideal lift chart of a random-guess binary classifier, with 10 bins and 3N=7P.

> [!success]- 答案
> $3N = 7P \Rightarrow P:N = 3:7$，正例佔 30%。隨機猜測時每個 bin 的正例比例都和整體一樣。
> - bin precision：每個 bin 都是 **0.3**
> - cumulated recall：0.1, 0.2, 0.3, …, 1.0（一條對角直線）
Q
> [!abstract]- 詳細推導
> **求正例比例：** $3N=7P\Rightarrow\frac PN=\frac37$，所以 $\frac{P}{P+N}=\frac{3}{3+7}=0.3$。
>
> **隨機猜測：** 分數和類別無關，排序等於隨機洗牌，每個 bin 都是整體的隨機抽樣，期望的正例比例都是 0.3：
> - bin precision：0.3, 0.3, …, 0.3（水平線）
> - 每個 bin 抓到 $\frac{1}{10}$ 的正例，所以 cumulated recall 第 $k$ 個 bin $=\frac{k}{10}$：0.1, 0.2, …, 1.0（對角線）
>
> **對照 Q10：** 完美分類器的 cumulated recall 曲線在上方，隨機猜測是對角線。實際的分類器介於兩者之間，越靠近完美的曲線越好。lift = bin precision / 0.3，隨機猜測的 lift 恆為 1。

### ==🔴Q12. Mean average precision==
Result 1: y n y；Result 2: n n y. If mAP@3 = p/q (simplest), what is p+q?

> [!success]- 答案：$19$
> AP = 每個命中位置的 precision 的平均。
> - Result 1：命中在第 1、3 位 → $(1/1 + 2/3)/2 = 5/6$
> - Result 2：命中在第 3 位 → $1/3$
> - mAP $= (5/6 + 1/3)/2 = 7/12$ → $7 + 12 = 19$

> [!abstract]- 詳細推導
> **AP 的定義：** 對每個命中（y）的位置 $k$，算 precision@$k$ = 前 $k$ 筆中 y 的比例，再對所有命中取平均。
>
> **Result 1（y n y）：**
>
> | 位置 k | 結果 | 前 k 筆 y 數 | precision@k |
> |---|---|---|---|
> | 1 | y | 1 | 1/1 ✓ |
> | 2 | n | 1 | （不算） |
> | 3 | y | 2 | 2/3 ✓ |
>
> $\text{AP}_1=\frac{1+\frac23}{2}=\frac{5/3}{2}=\frac56$
>
> **Result 2（n n y）：** 只在位置 3 命中，precision@3 $=\frac13$，$\text{AP}_2=\frac13$。
>
> **mAP：** $\frac{\frac56+\frac13}{2}=\frac{\frac56+\frac26}{2}=\frac{7/6}{2}=\frac{7}{12}$，$p+q=19$。
>
> **觀察：** 命中排得越前面 AP 越高，所以 AP 同時考慮「有沒有找到」和「排名」。

### Q13. Mean average precision
Result 1: y y n；Result 2: n n y.

> [!success]- 答案：$5$
> - Result 1：$(1/1 + 2/2)/2 = 1$
> - Result 2：$1/3$
> - mAP $= (1 + 1/3)/2 = 2/3$ → $2 + 3 = 5$

> [!abstract]- 詳細推導
> **Result 1（y y n）：** 命中在位置 1、2。
> - precision@1 $=\frac11=1$
> - precision@2 $=\frac22=1$
> - $\text{AP}_1=\frac{1+1}{2}=1$（相關的結果全部排在最前面，AP 達到最大值 1）
>
> **Result 2（n n y）：** $\text{AP}_2=\frac13$（同 Q12）。
>
> **mAP：** $\frac{1+\frac13}{2}=\frac{4/3}{2}=\frac23$，$p+q=5$。
>
> **對照 Q12：** Result 1 都有 2 個命中，但 y y n 比 y n y 的 AP 高（1 vs. 5/6），因為第二個命中排得比較前面。

### Q14. PRC plots

| Groundtruth | 0 | 0 | 1 | 0 | 1 | 0 | 1 |
|---|---|---|---|---|---|---|---|
| Likelihood | 35 | 45 | 55 | 65 | 75 | 85 | 95 |

1. Plot two curves: precision vs. likelihood and recall vs. likelihood.
2. Plot PRC.

> [!success]- 答案（P = 3、N = 4）
>
> | 閾值 θ（≥） | 35 | 45 | 55 | 65 | 75 | 85 | 95 | >95 |
> |---|---|---|---|---|---|---|---|---|
> | TP / FP | 3/4 | 3/3 | 3/2 | 2/2 | 2/1 | 1/1 | 1/0 | 0/0 |
> | Precision | 3/7 | 1/2 | 3/5 | 1/2 | 2/3 | 1/2 | 1 | NaN |
> | Recall | 1 | 1 | 1 | 2/3 | 2/3 | 1/3 | 1/3 | 0 |
>
> PRC 的點（recall, precision）：(1/3, 1)、(1/3, 1/2)、(2/3, 2/3)、(2/3, 1/2)、(1, 3/5)、(1, 1/2)、(1, 3/7)。

> [!abstract]- 詳細推導
> P = 3（分數 55, 75, 95），N = 4（分數 35, 45, 65, 85）。
>
> **掃描：** 從 θ = 35（全判 +，TP=3、FP=4）開始，θ 每跨過一個樣本就把它移出「判 +」：
>
> | θ | 剛被移出的樣本 | TP | FP | Precision | Recall |
> |---|---|---|---|---|---|
> | 35 | — | 3 | 4 | 3/7 | 3/3 = 1 |
> | 45 | 35（負） | 3 | 3 | 3/6 = 1/2 | 1 |
> | 55 | 45（負） | 3 | 2 | 3/5 | 1 |
> | 65 | 55（正） | 2 | 2 | 2/4 = 1/2 | 2/3 |
> | 75 | 65（負） | 2 | 1 | 2/3 | 2/3 |
> | 85 | 75（正） | 1 | 1 | 1/2 | 1/3 |
> | 95 | 85（負） | 1 | 0 | 1 | 1/3 |
> | >95 | 95（正） | 0 | 0 | NaN | 0 |
>
> **規律：** 移出負例 → precision 上升、recall 不變；移出正例 → recall 下降、precision 通常也下降。
>
> **1. 兩條對 θ 的曲線：** recall 是遞減的階梯（只在跨過正例時下降）；precision 上下跳動（呼應 Q5）。
>
> **2. PRC：** 把 (recall, precision) 依 θ 由大到小連起來：
> (1/3, 1) → (1/3, 1/2) → (2/3, 2/3) → (2/3, 1/2) → (1, 3/5) → (1, 1/2) → (1, 3/7)
> 最高分 95 是正例，所以起點是 $(\frac1P, 1)=(\frac13,1)$；終點 $(1,\frac{P}{P+N})=(1,\frac37)$，和 Q4 的結論一致。
> 同一個 recall 下 precision 會垂直往下掉（每多收一個負例就掉一次），所以 PRC 呈鋸齒狀。

> [!example]- Q14、Q15 的圖
> ![[q14q15_plots.png]]

### Q15. DET/ROC plots
Same dataset as Q14.
1. Plot FNR vs. likelihood and FPR vs. likelihood.
2. Plot DET.
3. Plot ROC.
4. What is the value of auROC?

> [!success]- 答案：auROC = 0.75
>
> | 閾值 θ（≥） | 35 | 45 | 55 | 65 | 75 | 85 | 95 | >95 |
> |---|---|---|---|---|---|---|---|---|
> | FPR | 1 | 3/4 | 1/2 | 1/2 | 1/4 | 1/4 | 0 | 0 |
> | FNR | 0 | 0 | 0 | 1/3 | 1/3 | 2/3 | 2/3 | 1 |
> | TPR | 1 | 1 | 1 | 2/3 | 2/3 | 1/3 | 1/3 | 0 |
>
> - DET 點（FPR, FNR）：(0,1)→(0,2/3)→(1/4,2/3)→(1/4,1/3)→(1/2,1/3)→(1/2,0)→(3/4,0)→(1,0)
> - ROC 點（FPR, TPR）：(0,0)→(0,1/3)→(1/4,1/3)→(1/4,2/3)→(1/2,2/3)→(1/2,1)→(3/4,1)→(1,1)
> - auROC：所有（正例, 負例）配對中，正例分數較高的比例。正例 55 贏 2 個負例、75 贏 3 個、95 贏 4 個 → $9/12 = 0.75$。

> [!abstract]- 詳細推導
> 沿用 Q14 的 TP、FP：TPR = TP/3，FNR = 1 − TPR，FPR = FP/4。
>
> | θ | TP | FP | TPR | FNR | FPR |
> |---|---|---|---|---|---|
> | 35 | 3 | 4 | 1 | 0 | 1 |
> | 45 | 3 | 3 | 1 | 0 | 3/4 |
> | 55 | 3 | 2 | 1 | 0 | 1/2 |
> | 65 | 2 | 2 | 2/3 | 1/3 | 1/2 |
> | 75 | 2 | 1 | 2/3 | 1/3 | 1/4 |
> | 85 | 1 | 1 | 1/3 | 2/3 | 1/4 |
> | 95 | 1 | 0 | 1/3 | 2/3 | 0 |
> | >95 | 0 | 0 | 0 | 1 | 0 |
>
> **1. 對 θ 的曲線：** FPR 遞減（只在跨過負例時下降），FNR 遞增（只在跨過正例時上升）。
>
> **2. DET / 3. ROC：** 依 θ 由大到小連點。從分數最高的樣本往下看：遇到正例 → ROC 往上 1/3 格（DET 往下 1/3 格）；遇到負例 → 往右 1/4 格。
> 由高到低的順序：95 正、85 負、75 正、65 負、55 正、45 負、35 負 → 上、右、上、右、上、右、右，就是答案中的路徑。
>
> **4. auROC，方法一（面積）：** ROC 下方由三塊長方形組成：
> - FPR 0 → 1/4，高 1/3：面積 $\frac14\cdot\frac13=\frac1{12}$
> - FPR 1/4 → 1/2，高 2/3：面積 $\frac14\cdot\frac23=\frac2{12}$
> - FPR 1/2 → 1，高 1：面積 $\frac12\cdot1=\frac6{12}$
>
> 合計 $\frac{1+2+6}{12}=\frac9{12}=0.75$。
>
> **方法二（配對計數）：** 共 $3\times4=12$ 組（正, 負）配對，數正例分數較高的組數：
>
> | 正例 | 贏過的負例 | 數量 |
> |---|---|---|
> | 55 | 35, 45 | 2 |
> | 75 | 35, 45, 65 | 3 |
> | 95 | 35, 45, 65, 85 | 4 |
>
> $\frac{2+3+4}{12}=0.75$ ✓，兩種方法結果相同。
