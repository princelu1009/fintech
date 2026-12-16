---
tags: [DCPR, quiz, optimization]
---
# Optimization

> [!info]- 本章觀念整理
> **1. 最佳化問題的兩大類方法**
>
> | 類別 | 代表方法 | 需要梯度？ | 特性 |
> |---|---|---|---|
> | Derivative-based | Gradient descent、Newton method | ✅ | 收斂快，但需可微，容易卡在 local optimum |
> | Derivative-free | Downhill Simplex Search (DSS)、GA、SA | ❌ | 只比較函數值，可處理不連續或不可微函數，但較慢 |
>
> 其中 GA 與 SA 是「隨機式（stochastic）」方法，靠隨機性跳出 local optimum，有機會找到 global optimum，但都**不保證**。DSS 則是確定性的局部搜尋。
>
> **2. Downhill Simplex Search（Nelder–Mead）**
> - 在 $n$ 維空間放一個由 $n+1$ 個點構成的 simplex（2D 是三角形）。
> - 每次把最差的點 $\mathbf{x}_w$ 往其他點的重心 $\bar{\mathbf{x}}$ 的另一側「翻過去」（reflection），依結果再做 expansion（走更遠）、contraction（縮回來）或 shrink（整個縮小）。
> - 整個過程只需要「比較誰的函數值比較小」，所以不需梯度。直覺上就像一隻變形蟲往下坡爬。
>
> **3. Genetic Algorithms（GA）**
> - 把解編碼成染色體（如 bit string），維持一個族群（population）。
> - 每一代：**selection**（fitness 高的較容易被選中）→ **crossover**（交換兩個父代的片段）→ **mutation**（隨機翻轉少數位元）。
> - 族群同時探索很多區域，所以比單點搜尋更不易卡住；各個體的 fitness 可獨立計算，容易平行化。
> - 成本：每代 $N$ 個個體、跑 $G$ 代，要評估 $N\times G$ 次函數值，所以慢。
>
> **4. Simulated Annealing（SA）**
> - 模擬金屬退火：溫度 $T$ 高時原子亂跑，慢慢降溫才會排成能量最低的結晶。
> - 每步隨機產生鄰近解，若函數值變好（$\Delta f<0$）就接受；變差時仍以機率 $P=e^{-\Delta f/T}$ 接受。
> - $T$ 大時常常接受變差的解（探索），$T$ 小時幾乎只接受變好的解（收斂）。常用降溫：$T_{k+1}=\alpha T_k$，$0<\alpha<1$。
> - 只有一條依序前進的解路徑，每步依賴上一步，因此不容易平行化。
>
> **5. Lagrange multipliers（等式限制下的極值）**
> - 問題：在 $g(\mathbf{x})=c$ 上求 $f(\mathbf{x})$ 的極值。
> - 直覺：沿著限制曲線移動時，$f$ 的等高線與限制曲線**相切**的地方才是極值點；相切代表兩者的法向量（梯度）平行：
> $$\nabla f(\mathbf{x})=\lambda\,\nabla g(\mathbf{x})$$
> - 作法：令 $L(\mathbf{x},\lambda)=f(\mathbf{x})-\lambda\,(g(\mathbf{x})-c)$，解 $\nabla_{\mathbf{x}}L=\mathbf{0}$ 與 $g(\mathbf{x})=c$ 的聯立方程式。
> - 解出的是「候選點」，還要比較函數值（或檢查邊界）判斷是最大還是最小。
> - 小技巧：若 $f=h(u)$ 且 $h$ 單調遞增（如 $\sqrt{\cdot}$、$\ln$），最大化 $f$ 等同最大化 $u$，可先簡化再求解（Q3）。

### Q1. About DSS
Which of the following statements about down-hill Simplex search (DSS) is/are correct?
1. No need to compute gradient.
2. Can only be used for continuous objective functions.
3. Can be trapped in local optimum.
4. Many variants exist.

> [!success]- 答案：1, 3, 4
> 1. ✅ DSS（Nelder-Mead）只比較函數值，透過 reflection、expansion、contraction 移動 simplex，不需梯度。
> 2. ❌ 因為只看函數值，不連續的目標函數也能用。
> 3. ✅ 仍是局部搜尋法，可能卡在 local optimum。
> 4. ✅ 有許多變形（不同的係數、重啟策略等）。

> [!abstract]- 詳細推導
> **DSS 一次迭代（以最小化為例）：**
> 1. **排序：** $f(\mathbf{x}_1)\le\cdots\le f(\mathbf{x}_{n+1})$，最差點 $\mathbf{x}_w=\mathbf{x}_{n+1}$。
> 2. **重心：** 除了最差點以外的 $n$ 個點取平均 $\bar{\mathbf{x}}=\frac1n\sum_{i=1}^{n}\mathbf{x}_i$。
> 3. **Reflection：** $\mathbf{x}_r=\bar{\mathbf{x}}+\alpha(\bar{\mathbf{x}}-\mathbf{x}_w)$（常用 $\alpha=1$）。
> 4. **Expansion：** 若 $\mathbf{x}_r$ 比目前最好的點還好，再走遠一點 $\mathbf{x}_e=\bar{\mathbf{x}}+\gamma(\mathbf{x}_r-\bar{\mathbf{x}})$（$\gamma=2$）。
> 5. **Contraction：** 若 $\mathbf{x}_r$ 仍很差，往內縮 $\mathbf{x}_c=\bar{\mathbf{x}}+\rho(\mathbf{x}_w-\bar{\mathbf{x}})$（$\rho=0.5$）。
> 6. **Shrink：** 都失敗時，所有點往最好的點縮 $\mathbf{x}_i\leftarrow\mathbf{x}_1+\sigma(\mathbf{x}_i-\mathbf{x}_1)$（$\sigma=0.5$）。
>
> 逐項檢查：
> 1. 上面每一步只用到「$f$ 值的大小比較」，完全沒有 $\nabla f$。✅
> 2. 比較函數值不需要連續性，所以不連續函數也能跑（只是效果可能較差）。❌
> 3. simplex 只會往「附近比較低」的方向移動並逐漸縮小，一旦縮進某個谷底就出不來，所以可能停在 local optimum。✅
> 4. $\alpha,\gamma,\rho,\sigma$ 可調、可加入隨機重啟、或與 SA 結合等，變形很多。✅

### Q2. About GAs
Which of the following statements about genetic algorithms (GAs) is/are correct?
1. GAs are slow when compared with derivative-based methods.
2. GAs can be parallelized easily.
3. The success of GAs highly depends on their encoding scheme.
4. GAs can find the global optimum.

> [!success]- 答案：1, 2, 3
> 1. ✅ 要評估大量個體、跑很多代，比用導數的方法慢。
> 2. ✅ 同一代各個體的 fitness 可以獨立平行計算。
> 3. ✅ 編碼方式決定 crossover / mutation 是否有意義，影響很大。
> 4. ❌ GA 是隨機搜尋，有機會找到全域最佳，但**不保證**。

> [!abstract]- 詳細推導
> **GA 流程：** 初始化族群 → 計算 fitness → selection → crossover → mutation → 產生下一代，重複 $G$ 代。
>
> 1. **速度：** 族群大小 $N$、代數 $G$，總共要評估 $N\times G$ 次目標函數（例如 $N=50$、$G=200$ 就是 10,000 次）。梯度法每步只要一次函數值加一次梯度，通常幾十步就收斂，所以 GA 慢很多。✅
> 2. **平行化：** 同一代裡，個體 $i$ 的 fitness $f(\mathbf{x}_i)$ 只跟自己有關，彼此獨立，可以分給 $N$ 個處理器同時算。✅
> 3. **編碼：** crossover 是把兩個染色體的片段互換。若編碼不好（例如一般二進位中 $7=0111$、$8=1000$，相鄰數值卻差了 4 個位元），互換或突變後的子代與父代差距很大，搜尋就變成亂跳；常改用 Gray code 或實數編碼。所以編碼方式直接影響成效。✅
> 4. **全域最佳：** mutation 讓任何解都有非零機率被產生，因此「有機會」找到 global optimum，但在有限代數內沒有任何保證。❌

### ==🔴Q3. Lagrange multipliers(hard to compute memorize it)==
Find the maximum value of $f(x,y)=\sqrt{6-x^2-y^2}$ subject to $x+y=2$.

> [!success]- 答案：$2$
> 最大化 $f$ 等同最小化 $x^2+y^2$。在 $x+y=2$ 上，$x^2+y^2$ 在 $x=y=1$ 時最小 = 2。
> 所以 $f_{\max} = \sqrt{6-2} = 2$。
> （Lagrange：$\nabla(x^2+y^2) = \lambda\nabla(x+y) \Rightarrow 2x = 2y = \lambda$。）

> [!abstract]- 詳細推導
> **Step 1：簡化目標函數。** $\sqrt{u}$ 是遞增函數，所以最大化 $f=\sqrt{6-x^2-y^2}$ 等同最大化 $6-x^2-y^2$，也就是最小化 $h(x,y)=x^2+y^2$。
>
> **Step 2：建立 Lagrangian。** 限制式 $g(x,y)=x+y=2$：
> $$L(x,y,\lambda)=x^2+y^2-\lambda(x+y-2)$$
>
> **Step 3：偏微分設為 0。**
> $$\frac{\partial L}{\partial x}=2x-\lambda=0,\qquad \frac{\partial L}{\partial y}=2y-\lambda=0\ \Rightarrow\ x=y=\frac{\lambda}{2}$$
>
> **Step 4：代回限制式。** $x+y=2\Rightarrow x=y=1$，$\lambda=2$。此時 $h=1+1=2$。
>
> **Step 5：確認是最小。** 代入 $y=2-x$：$h=x^2+(2-x)^2=2(x-1)^2+2\ge2$，所以 $h_{\min}=2$。
>
> **Step 6：求答案。** $f_{\max}=\sqrt{6-2}=2$。
>
> （另外，$f$ 的定義域需 $x^2+y^2\le6$，在直線上即 $x\in[1-\sqrt2,1+\sqrt2]$，端點處 $f=0$，比 2 小，不影響答案。）
>
> **幾何意義：** $f$ 是球面 $x^2+y^2+z^2=6$ 的上半部；直線 $x+y=2$ 上離原點最近的點是 $(1,1)$（距離 $\sqrt2$），離原點越近球面越高，所以最高點在那裡。

### Q4. Lagrange multipliers
Find the maximum value of $f(x,y)=6-x^2-2y^2$ subject to $x+2y=3$.

> [!success]- 答案：$3$
> $\nabla f = \lambda\nabla g$：$-2x = \lambda$，$-4y = 2\lambda \Rightarrow x = y$。
> 代入 $x + 2y = 3 \Rightarrow x = y = 1$，$f = 6 - 1 - 2 = 3$。

> [!abstract]- 詳細推導
> **Step 1：寫出梯度。** $f(x,y)=6-x^2-2y^2$，$g(x,y)=x+2y=3$：
> $$\nabla f=(-2x,\,-4y),\qquad \nabla g=(1,\,2)$$
>
> **Step 2：$\nabla f=\lambda\nabla g$。**
> $$-2x=\lambda,\qquad -4y=2\lambda$$
> 第二式得 $\lambda=-2y$，與第一式比較：$-2x=-2y\Rightarrow x=y$。
>
> **Step 3：代回限制式。** $x+2x=3\Rightarrow x=y=1$，$\lambda=-2$。
>
> **Step 4：計算函數值。** $f(1,1)=6-1-2=3$。
>
> **Step 5（用代入法驗證是最大）：** 由限制式 $x=3-2y$：
> $$f=6-(3-2y)^2-2y^2=-6y^2+12y-3=-6(y-1)^2+3\le3$$
> 開口向下的拋物線，頂點 $y=1$ 時取最大值 3。✅

### Q5. Lagrange multipliers for entropy function
Find the minimum and maximum values of $f(p_1, ..., p_n)=-\sum_{i=1}^n p_i \ln p_i$, where $\sum p_i=1$ and $0 \leq p_i \leq 1$.

> [!success]- 答案：最大值 $\ln n$，最小值 $0$
> - 最大：Lagrange $-\ln p_i - 1 = \lambda$，所有 $p_i$ 相等 $= 1/n$，$f = -n\cdot\frac1n\ln\frac1n = \ln n$（均勻分布最不確定）。
> - 最小：某一個 $p_i = 1$、其他為 0（約定 $0\ln0 = 0$），$f = 0$（完全確定）。

> [!abstract]- 詳細推導
> **最大值：**
>
> **Step 1：Lagrangian。** 限制式 $\sum p_i=1$：
> $$L=-\sum_{i=1}^n p_i\ln p_i-\lambda\Big(\sum_{i=1}^n p_i-1\Big)$$
>
> **Step 2：對 $p_i$ 偏微分。** 由 $\frac{d}{dp}(p\ln p)=\ln p+1$：
> $$\frac{\partial L}{\partial p_i}=-\ln p_i-1-\lambda=0\ \Rightarrow\ p_i=e^{-1-\lambda}$$
> 右邊和 $i$ 無關，所以所有 $p_i$ 相等。
>
> **Step 3：代回限制式。** $n\,p_i=1\Rightarrow p_i=\frac1n$。
>
> **Step 4：計算。** $f=-\sum_{i=1}^n\frac1n\ln\frac1n=-\ln\frac1n=\ln n$。
>
> **Step 5：確認是最大。** $\frac{\partial^2 f}{\partial p_i^2}=-\frac1{p_i}<0$、交叉項為 0，Hessian 負定，$f$ 是 concave，所以這個唯一駐點就是全域最大。
> （另解：Jensen 不等式，$\ln$ 為 concave：$\sum p_i\ln\frac1{p_i}\le\ln\sum p_i\cdot\frac1{p_i}=\ln n$。）
>
> **最小值：**
>
> **Step 6：每一項都非負。** 對 $p\in[0,1]$，$\ln p\le0$，所以 $-p\ln p\ge0$，因此 $f\ge0$。
>
> **Step 7：何時等於 0。** $-p\ln p=0$ 只在 $p=0$ 或 $p=1$ 時成立；又 $\sum p_i=1$，所以恰好一個 $p_i=1$、其餘為 0，$f_{\min}=0$。
> 最小值發生在邊界（$p_i=0$），不是 Lagrange 的內部駐點，所以要另外檢查邊界才找得到。
>
> **意義：** entropy 衡量不確定性，均勻分布（每個結果機率一樣）最難猜，$\ln n$ 最大；one-hot 分布結果確定，entropy 為 0。

### Q6. About SA
Which of the following statements about simulated annealing (SA) is/are correct?
1. SAs are slow when compared with derivative-based methods.
2. SAs can be parallelized easily.
3. SAs do not need to compute gradient.
4. SAs can find the global optimum.

（原題題幹誤植為 GAs，選項是在問 SA。）

> [!success]- 答案：1, 3
> 1. ✅ 需要大量隨機嘗試、慢慢降溫，比梯度法慢。
> 2. ❌ SA 是一條依序前進的馬可夫鏈，每一步依賴上一步，不容易平行化（和 GA 的族群不同）。
> 3. ✅ 只需比較函數值。
> 4. ❌ 理論上降溫無限慢才保證收斂到全域最佳，實務上不保證。

> [!abstract]- 詳細推導
> **SA 演算法：**
> 1. 從 $\mathbf{x}$ 隨機產生鄰近解 $\mathbf{x}'$，計算 $\Delta f=f(\mathbf{x}')-f(\mathbf{x})$。
> 2. 接受機率（Metropolis criterion）：
> $$P(\text{accept})=\begin{cases}1, & \Delta f\le0\\ e^{-\Delta f/T}, & \Delta f>0\end{cases}$$
> 3. 降溫 $T\leftarrow\alpha T$，重複直到 $T$ 很小。
>
> 例：$\Delta f=1$ 時，$T=10$ 接受機率 $e^{-0.1}\approx0.90$；$T=0.1$ 時 $e^{-10}\approx0.00005$。高溫時到處探索，低溫時只往下走。
>
> 逐項檢查：
> 1. 每步只走一小步、而且常常接受變差的解，要很多步（數千到數萬次函數評估）才收斂，比梯度法慢。✅
> 2. 第 $k+1$ 步的 $\mathbf{x}$ 取決於第 $k$ 步的結果（Markov chain），步驟之間不能同時計算，所以不易平行化（只能跑多條獨立的鏈）。❌
> 3. 上面的流程只用到 $f$ 值與 $\Delta f$，不用 $\nabla f$。✅
> 4. 理論上若用對數降溫 $T_k=\frac{c}{\ln(1+k)}$（夠大的 $c$），會以機率 1 收斂到 global optimum，但這需要無限多步；實務上用較快的 $T_{k+1}=\alpha T_k$，就沒有保證。❌
