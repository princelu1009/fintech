---
tags: [DCPR, quiz, gradient-descent]
---
# Gradient descent

### Q1. GD vector
Given a $3$-input function $f(x_1, x_2, x_3)=x_1^2+(x_1-x_2)^2+x_2x_3$:
1. What is the gradient of $f$ at [1 2 1]?
2. If the step size is 1, what is the next point to explore in vanilla gradient descent?

> [!success]- 答案：[0 3 2]、[1 -1 -1]
> $\frac{\partial f}{\partial x_1} = 2x_1 + 2(x_1-x_2)$，$\frac{\partial f}{\partial x_2} = -2(x_1-x_2) + x_3$，$\frac{\partial f}{\partial x_3} = x_2$
> 代入 [1 2 1]：$[2-2,\ 2+1,\ 2] = [0\ 3\ 2]$
> 下一點：$\mathbf{x} - \eta\nabla f = [1\ 2\ 1] - [0\ 3\ 2] = [1\ -1\ -1]$

> [!abstract]- 詳細推導
> **Step 1：對每個變數做偏微分。** 把 $f$ 拆成三項 $x_1^2$、$(x_1-x_2)^2$、$x_2x_3$，分別用 chain rule：
> $$\frac{\partial f}{\partial x_1}=2x_1+2(x_1-x_2)\cdot\frac{\partial(x_1-x_2)}{\partial x_1}=2x_1+2(x_1-x_2)$$
> $$\frac{\partial f}{\partial x_2}=0+2(x_1-x_2)\cdot(-1)+x_3=-2(x_1-x_2)+x_3$$
> $$\frac{\partial f}{\partial x_3}=x_2$$
>
> **Step 2：代入 $\mathbf{x}=[1\ 2\ 1]$。** 先算 $x_1-x_2=-1$：
> $$\frac{\partial f}{\partial x_1}=2(1)+2(-1)=0,\quad \frac{\partial f}{\partial x_2}=-2(-1)+1=3,\quad \frac{\partial f}{\partial x_3}=2$$
> $$\nabla f(1,2,1)=[0\ 3\ 2]$$
>
> **Step 3：vanilla GD 更新。** 往梯度的反方向走：
> $$\mathbf{x}_{\text{next}}=\mathbf{x}-\eta\nabla f(\mathbf{x})=[1\ 2\ 1]-1\cdot[0\ 3\ 2]=[1\ -1\ -1]$$
>
> **Step 4（檢查）：** $f(1,2,1)=1+1+2=4$，$f(1,-1,-1)=1+4+1=6$，函數值反而變大，表示步長 $\eta=1$ 太大，走過頭了，這也呼應 Q2 第 1 點：GD 的表現很依賴步長。

### Q2. About GD
Which of the following statements about gradient descent (GD) is/are correct?
1. GD's performance is heavily dependent on the starting point and the step size.
2. GD is not likely to be trapped in local optimum.
3. GD can be used for differentiable objective functions, with some finite number of non-differentiable points.
4. GD can use the momentum term to reduce zig-zag paths.
5. GD can be used to minimize $y(x)=|x|$.

> [!success]- 答案：1, 3, 4, 5
> 1. ✅ 起點決定掉進哪個谷，步長太大會震盪、太小會很慢。
> 2. ❌ GD 只看局部斜率，很容易困在 local minimum。
> 3. ✅ 只要有限個不可微點（如 ReLU 在 0），仍可使用。
> 4. ✅ momentum 累積之前的方向，可抵消來回的 zig-zag。
> 5. ✅ $|x|$ 只有 $x=0$ 一點不可微，符合第 3 點，可用 GD（固定步長時會在 0 附近震盪，需遞減步長）。

> [!abstract]- 詳細推導
> **GD 更新式：** $\mathbf{x}_{k+1}=\mathbf{x}_k-\eta\nabla f(\mathbf{x}_k)$。由一階 Taylor 展開
> $$f(\mathbf{x}-\eta\nabla f)\approx f(\mathbf{x})-\eta\|\nabla f\|^2$$
> 只有在 $\eta$ 夠小時，這個近似才成立，函數值才保證下降。
>
> 1. **起點與步長：** 更新式只用到「目前位置的梯度」，所以起點不同會收斂到不同的駐點；$\eta$ 太大時上式近似失效、會震盪或發散（如 Q1），太小則收斂很慢。✅
> 2. **local optimum：** 在任何 local minimum 都有 $\nabla f=0$，代入更新式得 $\mathbf{x}_{k+1}=\mathbf{x}_k$，GD 會停在那裡，無法分辨是不是 global。❌
> 3. **有限個不可微點：** 只要迭代點剛好落在不可微點的機率很小（或在該點用 subgradient 代替），更新式照樣可以執行。✅
> 4. **momentum：**
> $$\mathbf{v}_{k+1}=\beta\mathbf{v}_k-\eta\nabla f(\mathbf{x}_k),\qquad \mathbf{x}_{k+1}=\mathbf{x}_k+\mathbf{v}_{k+1}$$
> 在狹長山谷裡，垂直谷底的梯度分量一正一負，累加後互相抵消；沿谷底的分量同號，累加後變大。所以 zig-zag 減少、前進加快。✅
> 5. **$y=|x|$：** $y'=\operatorname{sign}(x)$（$x\neq0$），更新式為 $x_{k+1}=x_k-\eta\,\operatorname{sign}(x_k)$。每步固定移動 $\eta$，會朝 0 前進，到 0 附近時在 $\pm\eta$ 範圍內來回跳；若讓 $\eta_k\to0$，就能收斂到 0。✅

### ==🔴Q3. About derivatives==
Express $y'$ in terms of $y$ for the following functions:
1. $y=\frac{1}{1+e^{-x}}$
2. $y=\frac{1-e^{-x}}{1+e^{-x}}$
3. $y=\ln(1+e^x)$
4. $y=\frac{x}{1+|x|}$

> [!success]- 答案
> 1. Sigmoid：$y' = y(1-y)$
> 2. 此函數即 $\tanh(x/2)$：$y' = \frac{1}{2}(1-y^2)$
> 3. Softplus：$e^y = 1+e^x$，$y' = \frac{e^x}{1+e^x} = \frac{e^y-1}{e^y} = 1 - e^{-y}$
> 4. Softsign：$y' = \frac{1}{(1+|x|)^2}$，又 $1-|y| = \frac{1}{1+|x|}$，所以 $y' = (1-|y|)^2$
>
> 這些式子的好處是：反向傳播時可以直接用輸出值 $y$ 算導數，不必再存 $x$。

> [!abstract]- 詳細推導
> **1. Sigmoid $y=\dfrac{1}{1+e^{-x}}$**
> $$y'=\frac{-(-e^{-x})}{(1+e^{-x})^2}=\frac{1}{1+e^{-x}}\cdot\frac{e^{-x}}{1+e^{-x}}$$
> 又 $1-y=\dfrac{1+e^{-x}-1}{1+e^{-x}}=\dfrac{e^{-x}}{1+e^{-x}}$，所以
> $$y'=y(1-y)$$
>
> **2. $y=\dfrac{1-e^{-x}}{1+e^{-x}}$**
> 先改寫成 sigmoid：$y=\dfrac{2-(1+e^{-x})}{1+e^{-x}}=2\sigma(x)-1$，其中 $\sigma(x)=\dfrac{1}{1+e^{-x}}$。
> $$y'=2\sigma'(x)=2\sigma(1-\sigma)$$
> 由 $\sigma=\dfrac{1+y}{2}$、$1-\sigma=\dfrac{1-y}{2}$：
> $$y'=2\cdot\frac{1+y}{2}\cdot\frac{1-y}{2}=\frac{1}{2}(1-y^2)$$
> （分子分母同乘 $e^{x/2}$ 可得 $y=\dfrac{e^{x/2}-e^{-x/2}}{e^{x/2}+e^{-x/2}}=\tanh(x/2)$，與 $\tanh'=1-\tanh^2$ 再乘 chain rule 的 $\frac12$ 一致。）
>
> **3. Softplus $y=\ln(1+e^x)$**
> $$y'=\frac{e^x}{1+e^x}$$
> 由原式 $e^y=1+e^x\Rightarrow e^x=e^y-1$，代入：
> $$y'=\frac{e^y-1}{e^y}=1-e^{-y}$$
>
> **4. Softsign $y=\dfrac{x}{1+|x|}$**，分兩段：
> - $x>0$：$y=\dfrac{x}{1+x}$，$y'=\dfrac{(1+x)-x}{(1+x)^2}=\dfrac{1}{(1+x)^2}$
> - $x<0$：$y=\dfrac{x}{1-x}$，$y'=\dfrac{(1-x)+x}{(1-x)^2}=\dfrac{1}{(1-x)^2}$
> - $x=0$：左右導數都是 1。
>
> 合併得 $y'=\dfrac{1}{(1+|x|)^2}$。又
> $$|y|=\frac{|x|}{1+|x|}\ \Rightarrow\ 1-|y|=\frac{1}{1+|x|}$$
> 所以 $y'=(1-|y|)^2$。

### Q4. About derivatives (1/2)
Given $y=\ln(1+e^x)$, we can express $y'$ in terms of $y$, that is, $y'=1+g(y)$. Then what is g(0)?

> [!success]- 答案：$-1$
> 由 Q3，$y' = 1 - e^{-y}$，所以 $g(y) = -e^{-y}$，$g(0) = -1$。

> [!abstract]- 詳細推導
> **Step 1：** 由 Q3 第 3 題，$y'=\dfrac{e^x}{1+e^x}=1-e^{-y}$。
>
> **Step 2：對照形式 $y'=1+g(y)$。**
> $$1+g(y)=1-e^{-y}\ \Rightarrow\ g(y)=-e^{-y}$$
>
> **Step 3：** $g(0)=-e^{0}=-1$。
>
> （註：softplus 的值域是 $y>0$，$y=0$ 只是代入 $g$ 這個函數本身，對應 $x\to-\infty$ 時 $y'\to0$。）

### Q5. About derivatives (2/2)
Given $y=\frac{x}{1+|x|}$, we can express $y'$ in terms of $y$, that is, $y'=(1-h(y))^2$. Then what is h(-2)?

> [!success]- 答案：$2$
> $y' = (1-|y|)^2$，所以 $h(y) = |y|$，$h(-2) = 2$。

> [!abstract]- 詳細推導
> **Step 1：** 由 Q3 第 4 題，$y'=\dfrac{1}{(1+|x|)^2}=(1-|y|)^2$。
>
> **Step 2：對照形式 $y'=(1-h(y))^2$。**
> $$(1-h(y))^2=(1-|y|)^2\ \Rightarrow\ h(y)=|y|$$
>
> **Step 3：** $h(-2)=|-2|=2$。
>
> （註：softsign 的值域是 $-1<y<1$，這裡只是代入 $h$ 這個函數本身。）

### Q6. Directional derivatives (2D)
Compute the directional derivative of $f(x, y)=x \sin(y)$ at the point $(1, \pi)$ in the direction of $(3, -4)$.

> [!success]- 答案：$\frac{4}{5} = 0.8$
> $\nabla f = (\sin y,\ x\cos y) = (0,\ -1)$。
> 方向需先單位化：$\mathbf{u} = (3,-4)/5$。
> $D_\mathbf{u} f = \nabla f\cdot\mathbf{u} = 0 + (-1)(-4/5) = 4/5$。

> [!abstract]- 詳細推導
> **Step 1：定義。** 方向導數是沿著**單位向量** $\mathbf{u}$ 走時，函數的變化率：
> $$D_\mathbf{u}f=\lim_{h\to0}\frac{f(\mathbf{x}+h\mathbf{u})-f(\mathbf{x})}{h}=\nabla f\cdot\mathbf{u}$$
> 若方向向量沒單位化，結果會被向量長度放大，所以一定要先除以長度。
>
> **Step 2：偏微分。**
> $$\frac{\partial f}{\partial x}=\sin y,\qquad \frac{\partial f}{\partial y}=x\cos y$$
>
> **Step 3：代入 $(1,\pi)$。** $\sin\pi=0$，$\cos\pi=-1$：
> $$\nabla f(1,\pi)=(0,\ -1)$$
>
> **Step 4：單位化方向。** $\|(3,-4)\|=\sqrt{9+16}=5$，$\mathbf{u}=\left(\frac35,\ -\frac45\right)$。
>
> **Step 5：內積。**
> $$D_\mathbf{u}f=0\cdot\frac35+(-1)\cdot\left(-\frac45\right)=\frac45$$

### ==🔴Q7. Directional derivatives (3D)==
Compute the directional derivative of $f(x, y, z)=x \sin(y) e^z$ at the point $(1, \pi, 0)$ in the direction of $(3, -4, 12)$. (Simplest fraction.)

> [!success]- 答案：$\frac{4}{13}$
> $\nabla f = (\sin y\, e^z,\ x\cos y\, e^z,\ x\sin y\, e^z) = (0,\ -1,\ 0)$。
> $\|(3,-4,12)\| = 13$，$D_\mathbf{u} f = (-1)(-4/13) = 4/13$。

> [!abstract]- 詳細推導
> **Step 1：偏微分。** $f=x\sin y\,e^z$，三個變數是相乘的，各自微分時其他當常數：
> $$\frac{\partial f}{\partial x}=\sin y\,e^z,\qquad \frac{\partial f}{\partial y}=x\cos y\,e^z,\qquad \frac{\partial f}{\partial z}=x\sin y\,e^z$$
>
> **Step 2：代入 $(1,\pi,0)$。** $\sin\pi=0$，$\cos\pi=-1$，$e^0=1$：
> $$\nabla f(1,\pi,0)=(0,\ -1,\ 0)$$
>
> **Step 3：單位化方向。** $\|(3,-4,12)\|=\sqrt{9+16+144}=\sqrt{169}=13$：
> $$\mathbf{u}=\left(\frac{3}{13},\ -\frac{4}{13},\ \frac{12}{13}\right)$$
>
> **Step 4：內積。**
> $$D_\mathbf{u}f=0\cdot\frac{3}{13}+(-1)\cdot\left(-\frac{4}{13}\right)+0\cdot\frac{12}{13}=\frac{4}{13}$$

### Q8. Gradient of a two-input function
What is the gradient of $f(x,y)=\sin(x)e^y$ at $(\pi, 0)$?

> [!success]- 答案：$[-1,\ 0]^T$
> $\nabla f = (\cos x\, e^y,\ \sin x\, e^y)$，代入 $(\pi,0)$：$(-1,\ 0)$。

> [!abstract]- 詳細推導
> **Step 1：偏微分。**
> $$\frac{\partial f}{\partial x}=\cos x\,e^y,\qquad \frac{\partial f}{\partial y}=\sin x\,e^y$$
>
> **Step 2：代入 $(\pi,0)$。** $\cos\pi=-1$，$\sin\pi=0$，$e^0=1$：
> $$\nabla f(\pi,0)=\begin{bmatrix}-1\cdot1\\0\cdot1\end{bmatrix}=\begin{bmatrix}-1\\0\end{bmatrix}$$

### Q9. Gradient of a two-input function
If the gradient of $f(x,y)=\sin(x)e^y$ at $(\pi, 0)$ is $[a, b]^T$, what is $a+b$?

> [!success]- 答案：$-1$

> [!abstract]- 詳細推導
> 由 Q8，$\nabla f(\pi,0)=[-1,\ 0]^T$，所以 $a=-1$，$b=0$：
> $$a+b=-1+0=-1$$

### Q10. Gradient of a three-input function
What is the gradient of $f(x, y, z) = \frac{x}{y} + y\ln(z)+ze^y$?

> [!success]- 答案
> $\nabla f = \left[\ \frac{1}{y},\ \ -\frac{x}{y^2} + \ln z + z e^y,\ \ \frac{y}{z} + e^y\ \right]^T$

> [!abstract]- 詳細推導
> 逐項對每個變數偏微分（其他變數視為常數）。
>
> **對 $x$：** 只有 $\frac{x}{y}$ 含 $x$：
> $$\frac{\partial f}{\partial x}=\frac1y$$
>
> **對 $y$：** 三項都含 $y$：
> - $\frac{x}{y}=xy^{-1}\ \Rightarrow\ -xy^{-2}=-\frac{x}{y^2}$
> - $y\ln z\ \Rightarrow\ \ln z$
> - $ze^y\ \Rightarrow\ ze^y$
> $$\frac{\partial f}{\partial y}=-\frac{x}{y^2}+\ln z+ze^y$$
>
> **對 $z$：**
> - $y\ln z\ \Rightarrow\ \frac{y}{z}$
> - $ze^y\ \Rightarrow\ e^y$
> $$\frac{\partial f}{\partial z}=\frac yz+e^y$$

### Q11. Gradient of a three-input function
If the gradient of $f$ above at $(0, 1, 1)$ is $[a,b,c]^T$, then what is $a-b+c$?

> [!success]- 答案：$2$
> $a = 1$，$b = 0 + 0 + e = e$，$c = 1 + e$。
> $a - b + c = 1 - e + 1 + e = 2$。

> [!abstract]- 詳細推導
> 代入 Q10 的梯度，$(x,y,z)=(0,1,1)$，注意 $\ln1=0$、$e^1=e$：
> $$a=\frac{1}{1}=1$$
> $$b=-\frac{0}{1^2}+\ln1+1\cdot e^1=0+0+e=e$$
> $$c=\frac11+e^1=1+e$$
> $$a-b+c=1-e+(1+e)=2$$
> （$e$ 剛好消掉，所以答案是整數。）

### ==🔴Q12. Gradient in matrix formulas==
Give the simplest matrix format of the following expressions:
1. $\nabla \mathbf{c}^T\mathbf{x}$
2. $\nabla \mathbf{x}^T\mathbf{x}$
3. $\nabla \mathbf{c}^TA\mathbf{x}$
4. $\nabla \mathbf{x}^TA\mathbf{c}$
5. ==🔴$\nabla \mathbf{x}^TA\mathbf{x}$ (where $A$ is symmetric)==
6. ==🔴$\nabla \mathbf{x}^TA\mathbf{x}$ (where $A$ is asymmetric)==

> [!success]- 答案
> 1. $\mathbf{c}$
> 2. $2\mathbf{x}$
> 3. $A^T\mathbf{c}$（因為 $\mathbf{c}^TA\mathbf{x} = (A^T\mathbf{c})^T\mathbf{x}$）
> 4. $A\mathbf{c}$
> 5. $2A\mathbf{x}$
> 6. $(A + A^T)\mathbf{x}$
>
> 記法：把式子整理成 $\mathbf{v}^T\mathbf{x}$ 的形式，梯度就是 $\mathbf{v}$；二次式則是 $(A+A^T)\mathbf{x}$，對稱時化簡為 $2A\mathbf{x}$。

> [!abstract]- 詳細推導
> 方法：把純量寫成分量的和，對 $x_k$ 微分，再看結果是哪個向量的第 $k$ 個分量。以下 $a_{ij}$ 是 $A$ 的第 $(i,j)$ 元素。
>
> **1.** $\mathbf{c}^T\mathbf{x}=\sum_i c_ix_i$
> $$\frac{\partial}{\partial x_k}=c_k\ \Rightarrow\ \nabla=\mathbf{c}$$
>
> **2.** $\mathbf{x}^T\mathbf{x}=\sum_i x_i^2$
> $$\frac{\partial}{\partial x_k}=2x_k\ \Rightarrow\ \nabla=2\mathbf{x}$$
>
> **3.** $\mathbf{c}^TA\mathbf{x}=\sum_i\sum_j c_ia_{ij}x_j$，只有 $j=k$ 的項含 $x_k$：
> $$\frac{\partial}{\partial x_k}=\sum_i c_ia_{ik}=\sum_i (A^T)_{ki}c_i=(A^T\mathbf{c})_k\ \Rightarrow\ \nabla=A^T\mathbf{c}$$
>
> **4.** $\mathbf{x}^TA\mathbf{c}=\sum_i\sum_j x_ia_{ij}c_j$，只有 $i=k$ 的項含 $x_k$：
> $$\frac{\partial}{\partial x_k}=\sum_j a_{kj}c_j=(A\mathbf{c})_k\ \Rightarrow\ \nabla=A\mathbf{c}$$
> （也可以這樣看：$\mathbf{x}^TA\mathbf{c}$ 是純量，等於它的轉置 $\mathbf{c}^TA^T\mathbf{x}$，套用第 3 題把 $A$ 換成 $A^T$ 得 $(A^T)^T\mathbf{c}=A\mathbf{c}$。）
>
> **6.（一般 $A$）** $\mathbf{x}^TA\mathbf{x}=\sum_i\sum_j x_ia_{ij}x_j$，$x_k$ 可能出現在 $i=k$ 或 $j=k$ 的位置（product rule）：
> $$\frac{\partial}{\partial x_k}=\underbrace{\sum_j a_{kj}x_j}_{i=k}+\underbrace{\sum_i x_ia_{ik}}_{j=k}=(A\mathbf{x})_k+(A^T\mathbf{x})_k$$
> $$\Rightarrow\ \nabla=(A+A^T)\mathbf{x}$$
>
> **5.（$A$ 對稱）** $A^T=A$ 代入第 6 題：
> $$\nabla=(A+A)\mathbf{x}=2A\mathbf{x}$$
>
> **檢查：** 取 $A=I$，第 5 題變成 $\nabla\mathbf{x}^T\mathbf{x}=2\mathbf{x}$，與第 2 題一致。

### Q13. Gradient in matrix formulas (A symmetric)
Assuming matrix A is symmetric, give the simplest expressions:
1. $\nabla \mathbf{c}^T\mathbf{x}$ 2. $\nabla \mathbf{x}^T\mathbf{x}$ 3. $\nabla \mathbf{c}^TA\mathbf{x}$ 4. $\nabla \mathbf{x}^TA\mathbf{c}$ 5. $\nabla \mathbf{x}^TA\mathbf{x}$

> [!success]- 答案：$\mathbf{c}$、$2\mathbf{x}$、$A\mathbf{c}$、$A\mathbf{c}$、$2A\mathbf{x}$
> $A$ 對稱時 $A^T = A$，所以第 3、4 題答案相同。

> [!abstract]- 詳細推導
> 直接用 Q12 的一般結果，再代入 $A^T=A$：
>
> | 式子 | 一般 $A$ | $A$ 對稱 |
> |---|---|---|
> | $\nabla\mathbf{c}^T\mathbf{x}$ | $\mathbf{c}$ | $\mathbf{c}$ |
> | $\nabla\mathbf{x}^T\mathbf{x}$ | $2\mathbf{x}$ | $2\mathbf{x}$ |
> | $\nabla\mathbf{c}^TA\mathbf{x}$ | $A^T\mathbf{c}$ | $A\mathbf{c}$ |
> | $\nabla\mathbf{x}^TA\mathbf{c}$ | $A\mathbf{c}$ | $A\mathbf{c}$ |
> | $\nabla\mathbf{x}^TA\mathbf{x}$ | $(A+A^T)\mathbf{x}$ | $2A\mathbf{x}$ |
>
> 第 3、4 題相同的原因：$\mathbf{c}^TA\mathbf{x}$ 是純量，轉置後不變，$\mathbf{c}^TA\mathbf{x}=\mathbf{x}^TA^T\mathbf{c}=\mathbf{x}^TA\mathbf{c}$，兩者根本是同一個函數。
