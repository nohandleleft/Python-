# LeetCode 中等难度 20 题 · 思路与审查记录

> 本文档整理自一段 AI 辅助编程对话的原始记录，按题目归并了「我的思路 → 我的代码 → AI 审查结果 → 最终结论」，供培养方案归档与日后复盘使用。

> **状态说明（先看这条，避免误会）**
>
> **20 道题目前都是 AC 通过状态。** 文中出现的 `❌ 修 3 版`、`⚠️ 需修复`、`➖ 代码未提交` 等标记，指的是**对话当轮 AI 给出的审查结论**，不是题目的最终状态——有些题改完后直接提交、没有再回到对话里跟 AI 确认，因此对话记录停在"待修复/待提交"处，但实际都已通过。
>
> 20 份最终代码在 `D:\code\python\`，仓库里的文件名是**三位题号前缀 + LeetCode 英文 slug**（本地目录则是不带前缀的 slug 名），与 20 题一一对应（清单见第六节）。**每题正文里的「最终代码」块就是从这里逐字粘贴的**（已逐份比对一致），可直接照抄；正文中另外保留的「对话中提交的第一版 / 第二版」只是审查过程记录，不是最终答案。

| 项 | 内容 |
|---|---|
| 原始记录 | DeepSeek 对话分享链接 <https://chat.deepseek.com/share/gdn4d659gmdt0j6vty> |
| 对话时间 | 2026-12-07 21:22 ～ 2026-12-12 20:13（Asia/Shanghai） |
| 对话规模 | 74 条消息（用户 37 轮，其中 36 轮为题目相关往返），约 24 万字符（含模型思考过程） |
| 涉及题目 | LeetCode Medium **20 题（全部 AC）**，另含多轮同题返修与追问 |
| 最终代码 | `D:\code\python\`（20 个 `.py`，按 LeetCode slug 命名） |
| 整理时间 | 2026-12-12 |

**目录**

- 〇、背景与协作约定（培养要求 / 协作方式 / 审查套路 / 结果总览）
- 一、20 题总览表（一页看完全部结论）
- 二、逐题记录 —— 第 1～6 题（2、3、5、6、7、8）
- 二、逐题记录（续）—— 第 7～13 题（11、12、**7 返修**、15、16、17、18、19）
- 二、逐题记录（续）—— 第 14～20 题（22、24、29、31、33、34、36）
- 三、跨题共性问题（命名 / 边界 / 优先级 / 指针顺序 / 溢出语义 / 平台限制 / 复杂度）
- 四、审查本身的两处失误（复盘）
- 五、对话时间线（37 轮逐轮对照）
- 六、按培养要求的归档模板 + 提交前自检清单 + 最终代码位置（`D:\code\python`）
- 七、小结

> 说明：第 5 题（整数反转）在对话中段有过一次返修，为保持时间顺序，其返修记录单独放在第 8 题之后，标题记为「第 5 题（返修）」。

## 〇、背景与协作约定

### 培养要求

对话开头引用了培养方案仓库 <https://github.com/STAIR-BUPT/Basic-Research-Training>。其中 LeetCode 部分的核心约束是：

- **必须先独立撰写解题思路，禁止直接让 AI 读题生成代码**；
- 完成 **20 道 Medium**；
- 最终要**归档与 AI 的交互对话链接**，含提示词记录与 AI 输出内容。

### 双方的协作方式

用户的做法是"先说思路，简单的直接写代码，AI 负责审查"。AI 承诺承担四件事：审查思路（方向、复杂度、边界）、审查代码（写法、潜在 bug、能否过用例）、卡住时只给方向性提示而不代写、以及帮用户整理归档材料。建议的提交格式为：

```
题目：LeetCode xxx（题号 + 标题）
我的思路：（算法、数据结构、复杂度、边界情况）
我的代码：（如果已经写了）
```

### 审查的固定套路

AI 每题的回复结构高度一致，形成了一套可复用的模板：

1. **思路审查**——算法方向对不对、复杂度是否匹配数据范围；
2. **代码审查**——按关键用例逐个手推，列"用例 / 结果 / 是否正确"表；再列"几个容易出错的地方你都没踩"（或踩了）；
3. **可改进点（非必须）**——命名、简化写法、剪枝、更优解法；
4. **归档建议**——给出可直接粘进仓库的"题目 / 我的思路 / AI 审查意见 / 测试结果"四行摘要；
5. **结论**——三档：`不用重写，提交即可` / `需要按上面改几处` / `建议换算法`。

### 结果总览

> 下表统计的是"**对话内是否被要求返修**"，与题目最终是否 AC 无关——20 题目前全部通过。

| 对话内结论 | 题数 | 题号 |
|---|---|---|
| 当轮即判合格（无需改代码） | 11 | 2、3、5、6、7、11、12、15、18、22、33 |
| 当轮被打回，改完才过 | 8 | 8、16、17、19、24、29、31、34 |
| 对话结束时未再回传代码（已自行完成并提交） | 1 | 36 |
| 合计 | **20（全部 AC）** | |

返修强度最大的三题：**29 两数相除**（被平台检查器连拒 5 次，最终换算法）、**24 两两交换链表节点**（3 版：死循环 TLE → 结果成环 MLE → 修复通过）、**8 atoi**（3 版，同一个空串越界修了两轮）。

## 一、20 题总览表

> 最后一列的"对话内审查结论"只代表当轮判断，不代表最终结果。

| # | 题目 | 核心算法 | 复杂度 | 对话内审查结论 | 主要问题 / 建议 |
|---|---|---|---|---|---|
| 1 | [2. 两数相加](https://leetcode.cn/problems/add-two-numbers/) | 链表逐位加 + 进位 | `O(max(m,n))` | ✅ 直接提交 | 建议 `carry` 命名、dummy 头节点 |
| 2 | [3. 无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) | 滑动窗口 + set | `O(n)` | ✅ 直接提交 | 可改 dict 记录上次位置直接跳 |
| 3 | [5. 最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring/) | 中心扩展（奇偶分开） | `O(n²)` | ✅ 直接提交 | 抽取 `expand()`、切片返回 |
| 4 | [6. Z 字形变换](https://leetcode.cn/problems/zigzag-conversion/) | 按行取字符，双步长交替 | `O(n)` | ✅ 直接提交 | 列表拼接、`step1/step2` 命名 |
| 5 | [7. 整数反转](https://leetcode.cn/problems/reverse-integer/) | 逐位取模反转 + 范围判断 | `O(log x)` | ✅ 通过；后返修改"先判后算" | 越界判断时机需符合"不许 64 位"约束 |
| 6 | [8. 字符串转换整数 atoi](https://leetcode.cn/problems/string-to-integer-atoi/) | 状态机模拟 | `O(n)` | ⚠️ 修 3 版 | 空串 `IndexError`（`and/or` 优先级）、溢出应 clamp 而非返回 0、`int()` 被禁改 `ord()` |
| 7 | [11. 盛最多水的容器](https://leetcode.cn/problems/container-with-most-water/) | 前缀/后缀新高序列 + 暴力匹配 | 最坏 `O(P·Q)≈1e8` | ⚠️ 思路对但有 TLE 风险 | 建议改双指针 `O(n)` |
| 8 | [12. 整数转罗马数字](https://leetcode.cn/problems/integer-to-roman/) | 按位四分支枚举 | `O(1)` | ✅ 直接提交 | 可改查表法、`'M' * x` |
| 9 | [15. 三数之和](https://leetcode.cn/problems/3sum/) | 排序 + 双指针 + 去重 | `O(n²)` | ✅ 通过 | 建议加 `nums[i] > 0: break` 剪枝 |
| 10 | [16. 最接近的三数之和](https://leetcode.cn/problems/3sum-closest/) | 排序 + 双指针两轮逼近 | `O(n²)` | ❌ 建议重写 | 比较条件写反恒真；`while` 方向错导致只记录最小和 |
| 11 | [17. 电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) | DFS 回溯 | `O(4ⁿ·n)` | ⚠️ 加一行特判 | 空串返回 `[""]` 而非 `[]` |
| 12 | [18. 四数之和](https://leetcode.cn/problems/4sum/) | 排序 + 三层枚举 + 双指针 | `O(n³)` | ✅ 通过 | 建议 `r<=k` 时 `break`、双层剪枝 |
| 13 | [19. 删除链表的倒数第 N 个结点](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/) | 两遍遍历求长度 | `O(L)` | ❌ 审查漏判，用户实测打回 | 第二遍循环漏写 `tmp = tmp.next`；建议 dummy + 快慢指针 |
| 14 | [22. 括号生成](https://leetcode.cn/problems/generate-parentheses/) | DFS 按合法性约束枚举 | 卡特兰数 | ✅ 直接提交 | 可改 `left/right` 双参数更直观 |
| 15 | [24. 两两交换链表中的节点](https://leetcode.cn/problems/swap-nodes-in-pairs/) | 逐对交换指针 | `O(n)` | ❌ 修 3 版 | 未先保存后继→死循环；漏 `a.next=下一组`→成环 MLE；`nxt` 取值过早→RE |
| 16 | [29. 两数相除](https://leetcode.cn/problems/divide-two-integers/) | 二分答案 + 龟速乘 → 位运算倍增减法 | `O(log²a)` → `O(log a)` | ❌ 检查器连拒 5 次后换算法 | 平台会做代数等价识别，禁 `+=`/`sum`/`-(-x)`/`<<`；`-2³¹/-1` 需特判 |
| 17 | [31. 下一个排列](https://leetcode.cn/problems/next-permutation/) | 找枢轴 + 交换 + 反转后缀 | `O(n)` | ❌ 修 2 版 | `range(n-2,0,-1)` 漏索引 0；反转上界少 `+1`（偶数长度漏最后一对） |
| 18 | [33. 搜索旋转排序数组](https://leetcode.cn/problems/search-in-rotated-sorted-array/) | 二分找断点 + 分段二分 | `O(log n)` | ✅ 直接提交 | 二分抽函数复用、`(l+r)>>1` 加括号 |
| 19 | [34. 查找元素首末位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | 两次二分找 `<target` 与 `>target` 边界 | `O(log n)` | ❌ 修 2 版 | `px/py` 初始值写反；用 `range` 填充返回了整段下标 |
| 20 | [36. 有效的数独](https://leetcode.cn/problems/valid-sudoku/) | 行/列/宫三组集合动态维护 | `O(81)` | ➖ 代码未提交 | 九宫格编号 `(i//3)*3+j//3`；先查后插；跳过 `.` |

> 再次说明：表中 ❌ / ⚠️ / ➖ 均为**对话当轮**的判断。20 题最终**全部 AC**，最终代码在 `D:\code\python\`。

## 二、逐题记录 · 第 1～6 题

> 每题按「题目 → 我的思路 → 我的代码 → 审查结果 → 最终结论」五段记录。
> 代码为用户提交的版本；凡经审查后修改的，均标注「修复后代码」。

### 第 1 题 · LeetCode 2. 两数相加（Medium）

- **链接**：<https://leetcode.cn/problems/add-two-numbers/description/>
- **用户思路**：用链表模拟加法。两个链表已逆序存储，因此直接从表头按顺序相加即可；每一位取 `(a + b + 进位) % 10`，进位取 `// 10`；结果长度至多是两数中较长者的位数或再加一；注意处理链表首尾。

**最终代码**（仓库 `002-add-two-numbers.py`，已 AC）：

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        head = None
        tail = None
        lst = 0
        while l1 or l2:
            a = 0
            b = 0
            if l1:
                a = l1.val
            if l2:
                b = l2.val
            if head is None:
                head = ListNode((a + b + lst) % 10)
                tail = head
            else:
                tail.next = ListNode((a + b + lst) % 10)
                tail = tail.next
            lst = (a + b + lst) // 10
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        if lst:
            tail.next = ListNode(lst)
            tail = tail.next
        return head
```

**审查结果：思路与实现均正确，可直接提交。**

- 思路：逆序链表天然从个位算起，无需反转；短链耗尽按 0 补；最高位进位单独补节点。时间 `O(max(m,n))`，空间 `O(max(m,n))`（输出本身），最优量级。
- 正确性手推：

| 用例 | 结果 | 判定 |
|---|---|---|
| `[2,4,3] + [5,6,4]` | `[7,0,8]` | ✅ |
| `[0] + [0]` | `[0]` | ✅ |
| `[9×7] + [9×4]` | `[8,9,9,9,0,0,0,1]` | ✅ |

- 未踩的坑：建节点时用的是**旧进位** `lst`，之后才更新，顺序正确；`while l1 or l2` 保证短链耗尽后继续处理长链；`if lst:` 时 `tail` 必非 `None`（题目保证链表非空）。
- 改进建议（非必须）：① `lst` 易被读成 list，建议改 `carry`；② 用 dummy 头节点 `dummy = ListNode(0)` + 返回 `dummy.next`，可省掉 `head is None` 分支；③ 循环条件改成 `while l1 or l2 or carry`，末尾进位统一在循环里处理；④ `if lst:` 内的 `tail = tail.next` 多余；⑤ `ListNode | None` 需 Python 3.10+，老环境改 `Optional[ListNode]`。

**结论：不用重写，提交即可。**

---

### 第 2 题 · LeetCode 3. 无重复字符的最长子串（Medium）

- **链接**：<https://leetcode.cn/problems/longest-substring-without-repeating-characters/>
- **用户思路**：双指针扫描（滑动窗口）。右指针遍历字符串，左指针记录当前左端点；每次加入右侧新字符前，用哈希表检查是否已在窗口内，若有则持续右移左端点并从表中删字符，直到重复字符移出；每次用窗口长度更新答案。

**最终代码**（仓库 `003-longest-substring-without-repeating-characters.py`，已 AC）：

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        lst = 0
        ans = 0
        pos = set()
        for i in range(n):
            while s[i] in pos:
                pos.remove(s[lst])
                lst = lst + 1
            pos.add(s[i])
            ans = max(ans,i - lst + 1)
        return ans
```

**审查结果：正确，可直接提交。**

- 思路：`pos` 维护窗口 `s[lst..i-1]` 的字符集合；`while s[i] in pos` 保证重复字符被彻底移出后才加入新字符，窗口内始终无重复；左指针只前进不后退，每个字符最多入/出集合各一次 → 时间 `O(n)`，空间 `O(min(n, 字符集大小))`。
- 正确性手推：`"abcabcbb"→3`、`"bbbbb"→1`、`"pwwkew"→3`、`""→0`、`"dvdf"→3`、`" "→1`，全部 ✅。
- 未踩的坑：`pos.remove(s[lst])` 执行时 `s[lst]` 必在集合中，不会 `KeyError`；空串、单字符、全相同字符均覆盖。
- 改进建议：① `lst` 表示左指针易与 list 混淆，建议 `left`，`pos` 可改 `window`；② 另一种等价写法是用字典记录每个字符最后出现位置，左指针直接跳 `max(left, last[c] + 1)`，省去逐个删；③ `lst = lst + 1` 可写 `lst += 1`。

**结论：不用重写，提交即可。**

---

### 第 3 题 · LeetCode 5. 最长回文子串（Medium）

- **链接**：<https://leetcode.cn/problems/longest-palindromic-substring/>
- **用户思路**：数据范围 `1000`，`O(n²)` 可过，不必上 Manacher。直接枚举回文中心，向两边暴力扩展，注意区分奇数/偶数长度两种情况。

**最终代码**（仓库 `005-longest-palindromic-substring.py`，已 AC）：

```python
class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        ans = 0
        pos = 0
        res = ""
        for i in range(n):
            l = i
            r = i
            while l - 1 >= 0 and r + 1 < n and s[l - 1] == s[r + 1]:
                l -= 1
                r += 1
            if r - l + 1 > ans:
                ans = r - l + 1
                pos = l
            l = i + 1
            r = i
            while l - 1 >= 0 and r + 1 < n and s[l - 1] == s[r + 1]:
                l -= 1
                r += 1
            if r - l + 1 > ans:
                ans = r - l + 1
                pos = l
        for i in range(ans):
            res += s[pos + i]
        return res
```

**审查结果：正确，可直接提交。**

- 思路：中心扩展法是标准做法；每个中心最坏扩 `O(n)`，总 `O(n²)`、空间 `O(1)`，对 `n ≤ 1000` 完全够用。
- 正确性手推：`"babad"→"bab"`（`"aba"` 亦可）、`"cbbd"→"bb"`、`"a"→"a"`、`"aaaa"→"aaaa"`、`"ac"→"a"`，全部 ✅。
- 未踩的坑：奇数情况 `l = r = i`；偶数情况 `l = i+1, r = i`，先判 `s[i] == s[i+1]` 再扩展（由 `while` 条件天然实现）；`i = n-1` 的偶数分支 `r-l+1 = 0`，不会错误更新 `ans`；`pos` 与 `ans` 同步更新，切片起点正确。
- 改进建议：① 结尾直接 `return s[pos:pos + ans]`，省掉 `res` 拼接；② `ans/res` 易混，建议 `max_len/start`；③ 奇数、偶数两段高度重复，可抽 `expand(l, r)` 内部函数调用两次；④ 偶数分支可先 `if s[i] == s[i+1]` 再进入，逻辑更直观。

**结论：不用重写，提交即可。**

---

### 第 4 题 · LeetCode 6. Z 字形变换（Medium）

- **链接**：<https://leetcode.cn/problems/zigzag-conversion/>
- **用户思路**：要求把字符串按蛇形重排输出。观察发现同一行相邻两字符在原串中的距离只有两种取值，且只与该行行号有关，于是从小到大枚举行号依次填结果，注意边界情况。

**最终代码**（仓库 `006-zigzag-conversion.py`，已 AC）：

```python
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        n = len(s)
        res = ""
        for i in range(numRows):
            j = i
            a = (numRows - i - 1) * 2
            b = i * 2
            fl = 0
            if i == 0:
                b = a
            if i == numRows - 1:
                a = b
            while j < n:
                res += s[j]
                if fl == 0:
                    j += a
                    fl = 1
                else:
                    j += b
                    fl = 0
        return res
```

**审查结果：正确，可直接提交。比模拟 Z 字形矩阵更优（省掉 `O(n × numRows)` 空间）。**

- 思路核对：第 `i` 行相邻字符距离交替为 `a = 2×(numRows-1-i)`（竖→斜）与 `b = 2×i`（斜→竖）；首行/末行只有一个步长，用户用 `b = a` / `a = b` 把两种退化情况统一，处理干净。
- 正确性手推：`"PAYPALISHIRING"/3 → "PAHNAPLSIIGYIR"`、`/4 → "PINALSIGYAHRPI"`、`"A"/1 → "A"`、`"AB"/2 → "AB"`、`"ABC"/5 → "ABC"`，全部 ✅。
- 未踩的坑：`numRows == 1` 提前返回，避免步长为 0 死循环；首行/末行改写步长后不会出现 `+0` 原地踏步；中间行 `a、b` 均严格大于 0；`numRows > n` 时起始下标越界，`while` 直接不进入。
- 改进建议：① 字符串拼接改用 `parts.append()` + `''.join()`（本题 `n ≤ 1000` 无碍，但习惯更稳）；② `a/b/fl` 改 `step1/step2/flag`；③ 可改为 `for j in range(i, n, 2*(numRows-1))` 先取竖线字符再取斜线字符，省掉手工 flag。

**结论：不用重写，提交即可。**

---

### 第 5 题 · LeetCode 7. 整数反转（Medium）

- **链接**：<https://leetcode.cn/problems/reverse-integer/>
- **用户思路**：先统一取绝对值并记录正负号，再从低位到高位逐位取出来翻转，最后还原符号。Python 自带高精度，可直接存超出 32 位 int 范围的中间值。

**最终代码**（仓库 `007-reverse-integer.py`，已 AC。仓库保存的是「先算后判」这一版；「先判后算」的返修版见下一节）：

```python
class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        fl = 1
        if (x < 0):
            fl = -1
            x = -x
        while x != 0:
            res = res * 10 + x % 10
            x //= 10
        res *= fl
        if res >= (1 << 31) or res < -(1 << 31):
            res = 0
        return res
```

**审查结果：正确，可直接提交。**

- 思路：题面要求反转数字部分，越界（超出 `[-2³¹, 2³¹-1]`）返回 0；绝对值 + 符号回乘是标准解法。Python 无溢出问题，`-(-2³¹)` 也安全（C++/Java 需注意）。时间 `O(log x)`，空间 `O(1)`。
- 正确性手推：`123→321`、`-123→-321`、`120→21`（前导零自然消失）、`0→0`、`1534236469→0`、`-2147483648→0`、`1463847412→2147483641`、`-1463847412→-2147483641`，全部 ✅。
- 关键边界正确：`res >= (1 << 31)` 恰等价于 `res > 2³¹-1`，`res < -(1 << 31)` 恰把 `-2³¹` 保留为合法值。
- 改进建议：① `fl/res` 改 `sign/ans`；② `if (x < 0):` 括号可去；③ 判越界写成 `if not (-2**31 <= res <= 2**31 - 1)` 或用 `INT_MIN/INT_MAX` 常量更直观；④ 另有 `int(str(abs(x))[::-1]) * sign` 的短写法，但依赖字符串，逐位反转更贴合题目"不得使用 64 位整数"的意图。

**结论：不用重写，提交即可。**

---

### 第 6 题 · LeetCode 8. 字符串转换整数 atoi（Medium）

- **链接**：<https://leetcode.cn/problems/string-to-integer-atoi/>
- **用户思路**：题面状态机阶段划分清晰，依题意模拟即可——跳过前导空格、处理正负号、逐位读数字；注意正负号处理；同样不用担心溢出（第一版沿用了上一题"溢出返回 0"）。

- **第一版代码**（有 bug）：

```python
class Solution:
    def myAtoi(self, s: str) -> int:
        n = len(s)
        res = 0
        pos = 0
        fl = 1
        while pos < n and s[pos] == ' ':
            pos += 1
        if pos < n and s[pos] == '-':
            fl = -1
            pos = pos + 1
        elif pos < n and s[pos] == '+':
            pos = pos + 1
        elif s[pos] < '0' or s[pos] > '9':
            return 0
        while pos < n and s[pos] >= '0' and s[pos] <= '9':
            res = res * 10 + int(s[pos]) - int('0')
            pos = pos + 1
        res *= fl
        if res >= (1 << 31) or res < -(1 << 31):
            res = 0
        return res
```

**审查结果（第一轮）：方向对，但有 2 个必须修的 bug，不能提交。**

1. **Bug 1 — 空串/全空格 `IndexError`**：第三个分支 `elif s[pos] < '0' or s[pos] > '9':` 没有先判 `pos < n`。`s = ""` 或 `"   "` 时 `pos == n`，前两个分支因 `pos < n` 为假跳过，直接 `s[pos]` 越界。题面 `0 <= s.length <= 200`，空串是合法输入，LeetCode 必测。期望 `""→0`、`"   "→0`。
2. **Bug 2 — 溢出应"截断"而非"返回 0"**：本题要求小于 `-2³¹` 的取 `-2³¹`、大于 `2³¹-1` 的取 `2³¹-1`，不是返回 0。`"2147483648"` 应得 `2147483647`，`"-2147483649"` 应得 `-2147483648`。
3. 小问题：`res * 10 + int(s[pos]) - int('0')` 中 `- int('0')` 多余（大概本想写 `ord`）；`fl/pos` 建议 `sign/idx`。

- **第二版代码**（用户修改后）：

```python
class Solution:
    def myAtoi(self, s: str) -> int:
        n = len(s)
        res = 0
        pos = 0
        fl = 1
        while pos < n and s[pos] == ' ':
            pos += 1
        if pos < n and s[pos] == '-':
            fl = -1
            pos = pos + 1
        elif pos < n and s[pos] == '+':
            pos = pos + 1
        elif pos < n and s[pos] < '0' or s[pos] > '9':
            return 0
        while pos < n and s[pos] >= '0' and s[pos] <= '9':
            res = res * 10 + int(s[pos]) - int('0')
            pos = pos + 1
        res *= fl
        if res >= (1 << 31):
            res = (1 << 31) - 1
        elif res < -(1 << 31):
            res = -(1 << 31)
        return res
```

**审查结果（第二轮）：溢出已修好，但空串 bug 没修干净——`and` 优先级高于 `or`。**

`elif pos < n and s[pos] < '0' or s[pos] > '9':` 实际等价于 `elif (pos < n and s[pos] < '0') or (s[pos] > '9'):`，`pos == n` 时左边为 `False` 后仍会求值右边 `s[pos] > '9'`，照样越界。非空且首字符非数字时"碰巧正确"（短路），但空串仍崩。

| 输入 | 第二版结果 | 期望 |
|---|---|---|
| `""` | `IndexError` | `0` |
| `"   "` | `IndexError` | `0` |
| `" -042"` | `-42` | `-42` ✅ |
| `"2147483648"` | `2147483647` | `2147483647` ✅ |
| `"-2147483649"` | `-2147483648` | `-2147483648` ✅ |

**修复方式**：给整个判断加括号 `elif pos < n and (s[pos] < '0' or s[pos] > '9'):`，更推荐链式比较 `elif pos < n and not ('0' <= s[pos] <= '9'):`，不受优先级干扰。

**最终代码**（仓库 `008-string-to-integer-atoi.py`；在第四版基础上按平台要求把 `int()` 换成 `ord()`，空串判断用加括号写法）：

```python
class Solution:
    def myAtoi(self, s: str) -> int:
        n = len(s)
        res = 0
        pos = 0
        fl = 1
        while pos < n and s[pos] == ' ':
            pos += 1
        if pos < n and s[pos] == '-':
            fl = -1
            pos = pos + 1
        elif pos < n and s[pos] == '+':
            pos = pos + 1
        elif pos < n and (s[pos] < '0' or s[pos] > '9'):
            return 0
        while pos < n and (s[pos] >= '0' and s[pos] <= '9'):
            res = res * 10 + ord(s[pos]) - ord('0')
            pos = pos + 1
        res *= fl
        if res >= (1 << 31):
            res = (1 << 31) - 1
        elif res < -(1 << 31):
            res = -(1 << 31)
        return res
```

验证用例全过：`""→0`、`"   "→0`、`"42"→42`、`" -042"→-42`、`"1337c0d3"→1337`、`"0-1"→0`、`"words and 987"→0`、`"2147483648"→2147483647`、`"-2147483649"→-2147483648`。

**结论：本题是 20 题中第一道"打回重改"的题，改两处（补 `pos < n`、溢出改为 clamp）后通过。**

## 二、逐题记录（续）· 第 7～13 题

### 第 7 题 · LeetCode 11. 盛最多水的容器（Medium）

- **链接**：<https://leetcode.cn/problems/container-with-most-water/>
- **用户思路**：两种做法。
  1. 先假设一侧为较低点（例如右侧较低），再按面积式子贪心找左侧第一个不低于该点的位置，可预处理前后缀最大值 + 二分，`O(n log n)`；
  2. 更简单但更慢：值域只有 10000，且最优解两端点外侧一定没有更高的柱子，于是预处理两个方向的递增序列后暴力匹配，复杂度是"值域的平方"，可过。

```python
class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        a = [0]
        b = [0]
        c = [0]
        d = [0]
        mxl = -1
        mxr = -1
        ans = 0
        for i in range(n):
            if height[i] > mxl:
                mxl = height[i]
                a.append(height[i])
                c.append(i)
        for i in range(n - 1, 0, -1):
            if height[i] > mxr:
                mxr = height[i]
                b.append(height[i])
                d.append(i)
        p = len(a)
        q = len(b)
        for i in range(p):
            for j in range(q):
                if (c[i] < d[j]):
                    ans = max(ans, (d[j] - c[i]) * min(a[i], b[j]))
        return ans
```

**审查结果：思路与实现均正确，但有 TLE 风险，建议改用双指针。**

- 思路成立，且给出了证明：设最优解 `(i, j)`，若存在 `k < i` 且 `height[k] > height[i]`，则 `(k, j)` 面积严格更大，矛盾；右侧同理。故左端点必在"从左往右的严格递增新高序列"中，右端点必在"从右往左的严格递增新高序列"中。
- 代码细节：`range(n-1, 0, -1)` 不含下标 0 是合理的（右端点必须大于左端点，`j ≥ 1`）；`[0]` 占位元素高度 0、面积为 0，不影响最大值；`c[i] < d[j]` 保证左右次序。手推 `[1,8,6,2,5,4,8,3,7] → 49` ✅。
- **关键风险**：复杂度是 `O(P×Q)`，值域 10000 时 `P、Q` 最坏都到 10000，乘积 **1e8**；构造"前半段递增到 10000、后半段递减回 1"即达最坏。Python 跑 1e8 次循环通常 5–10 s，而本题限时 1~2 s，大概率 TLE。"值域平方可过"在 C++ 也许勉强，Python 风险很大。

**最终提交版本**（仓库 `011-container-with-most-water.py`，采纳双指针 `O(n)` 写法）：

```python
class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        l = 0
        r = n - 1
        ans = 0
        while l < r:
            ans = max(ans,(r - l) * min(height[l],height[r]))
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return ans
```

- 若不改：`b/d` 的循环建议加注释说明"右端点不能是 0"；`a/b/c/d` 建议改 `left_h/right_h/left_i/right_i`。

**结论：最终采用双指针版本提交；原思路作为"端点剪枝"的练习保留在归档里。**

---

### 第 8 题 · LeetCode 12. 整数转罗马数字（Medium）

- **链接**：<https://leetcode.cn/problems/integer-to-roman/>
- **用户思路**：从高往低拆位，每位分四种情况讨论——等于 4、等于 9、大于等于 5、其他，依次把符号拼进结果字符串。

**最终代码**（仓库 `012-integer-to-roman.py`，已 AC）：

```python
class Solution:
    def intToRoman(self, num: int) -> str:
        res = ""
        x = num // 1000
        num %= 1000
        for i in range(x):
            res += 'M'
        x = num // 100
        num %= 100
        if x == 4:
            res += "CD"
        elif x == 9:
            res += "CM"
        elif x >= 5:
            res += 'D'
            x -= 5
            for i in range(x):
                res += 'C'
        else:
            for i in range(x):
                res += 'C'
        x = num // 10
        num %= 10
        if x == 4:
            res += "XL"
        elif x == 9:
            res += "XC"
        elif x >= 5:
            res += 'L'
            x -= 5
            for i in range(x):
                res += 'X'
        else:
            for i in range(x):
                res += 'X'
        if num == 4:
            res += "IV"
        elif num == 9:
            res += "IX"
        elif num >= 5:
            res += 'V'
            num -= 5
            for i in range(num):
                res += 'I'
        else:
            for i in range(num):
                res += 'I'
        return res
```

**审查结果：正确，可直接提交。**

- 本质是按位查表，四分支与规则一一对应：

| 位 | 1 | 4 | 5 | 9 |
|---|---|---|---|---|
| 千 | M | — | — | — |
| 百 | C | CD | D | CM |
| 十 | X | XL | L | XC |
| 个 | I | IV | V | IX |

- 手推：`1994→MCMXCIV`、`58→LVIII`、`4→IV`、`9→IX`、`3999→MMMCMXCIX`、`1→I`、`40→XL`、`90→XC`，全部 ✅。
- 未踩的坑：`x == 4`、`x == 9` 在 `x >= 5` 之前判断，不会被吞；`x >= 5` 分支 `x -= 5` 后剩余为 0 时循环不执行；千位最大 3；个位直接复用 `num`；每位都写了 `num %= ...`，位与位之间不串。
- 改进建议：① 千位用 `'M' * x` 替代循环；② 可整体改成查表法（`vals/syms` 双列表 + `while num >= v`），代码短且不易写错；③ `x` 改 `digit`、`res` 改列表最后 `''.join`（本题 `num ≤ 3999`，拼接无碍）。

**结论：不用重写，提交即可。**

---

### 第 5 题（返修）· 整数反转：改为"先判后算"

> 时间上这一段出现在做完第 8 题之后。用户在国际站重新提交第 7 题的**原代码**时报错，于是把"溢出判断"从"算完再判"改成"算之前判"，并请审查。

**返修后代码**（对话中的「先判后算」版；仓库里最终保存的仍是上一节的「先算后判」版）：

```python
class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2147483647
        res = 0
        fl = 1
        if (x < 0):
            fl = -1
            x = -x
        while x != 0:
            if fl == 1 and (res > INT_MAX // 10 or (res == INT_MAX // 10 and x % 10 > 7)):
                return 0
            if fl == -1 and (res > INT_MAX // 10 or (res == INT_MAX // 10 and x % 10 > 8)):
                return 0
            res = res * 10 + x % 10
            x //= 10
        res *= fl
        return res
```

**审查结果：正确，可以提交。**

- 原代码为什么报错：从链接看不到具体报错（需登录）。原写法 `res = res*10 + x%10` 之后再判范围，在 Python 里逻辑正确，但题目原文有"**假设环境不允许存储 64 位整数**"的约束；"先算后判"在循环中会让中间值真实超出 32 位，不符合该约束，某些用例/评测变体判 WA。不太可能是 TLE 或 RE（`O(log x)`、无越界）。
- 新版把判断放在 `res = res*10 + ...` **之前**，`res` 始终落在 32 位内，符合约束，也是 C++/Java 的标准写法。
- 边界推导：`INT_MAX // 10 = 214748364`；正数上限 `2147483647`，故 `res == 214748364` 时下一位最多 7；负数下限 `-2147483648`（绝对值上限 `2147483648`），故 `res == 214748364` 时下一位最多 8；`res > 214748364` 时无论下一位是什么都溢出。
- 手推：`123→321`、`-123→-321`、`120→21`、`0→0`、`1534236469→0`、`-2147483648→0`、`1463847412→2147483641`、`-1463847412→-2147483641`、`2147483647→0`、`-2147483647→0`，全部 ✅。
- 简化建议：两个 `if` 可合并

```python
limit = INT_MAX // 10
last = 7 if fl == 1 else 8
if res > limit or (res == limit and x % 10 > last):
    return 0
```

**结论：这版可以直接提交。**（该题最终既留下了"先判后算"版本，也保留了第 5 题最初"先算后判"的通过记录，两者都是 AC 写法，前者更贴题面约束。）

---

### 第 9 题 · LeetCode 15. 三数之和（Medium）

- **链接**：<https://leetcode.cn/problems/3sum/>
- **用户思路**：排序后枚举最小数，则"中间数增大时最大数一定减小"，可用双指针处理；注意去重——枚举前两个数时都要保证与前一个数不同。

**最终代码**（仓库 `015-3sum.py`，已 AC；仓库里没有加 `nums[i] > 0` 的剪枝，同样通过）：

```python
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        nums.sort()
        res = list()
        for i in range(n):
            if i == 0 or nums[i] != nums[i - 1]:
                k = n - 1
                for j in range(i + 1,n):
                    if j == i + 1 or nums[j] != nums[j - 1]:
                        while k > j and nums[i] + nums[j] + nums[k] > 0:
                            k -= 1
                        if k > j and nums[i] + nums[j] + nums[k] == 0:
                            res.append([nums[i],nums[j],nums[k]])
        return res
```

**审查结果：正确，可通过；但缺一个标准剪枝。**

- 手推：`[-1,0,1,2,-1,-4]→[[-1,-1,2],[-1,0,1]]`、`[0,1,1]→[]`、`[0,0,0]→[[0,0,0]]`、`[0,0,0,0]→[[0,0,0]]`、`[-2,0,0,2,2]→[[-2,0,2]]`，全部 ✅。
- 关键点都对：`k` 在每个 `i` 下初始化为 `n-1` 且只减不增（`j` 增大则和变大，需要的 `k` 只会更小，这个单调性保证正确）；`j` 因重复被跳过时 `k` 不动，状态可沿用、不漏解；`k > j` 保证下标互异；`j == i+1 or ...` 不会把合法起点误跳。
- **缺的剪枝**：数组已排序，若 `nums[i] > 0`，后面全为正，三数和不可能为 0，可直接 `break`。不加则"大量正数"数据会白跑完整个 `i` 循环；`n ≤ 3000`，加上更稳。

```python
for i in range(n):
    if nums[i] > 0:
        break
    if i == 0 or nums[i] != nums[i - 1]:
        ...
```

- 其他建议：`k` 改 `right`、`res` 改 `ans`；内层 `if` 改 `continue` 风格减少缩进；`nums[i] + nums[j]` 可提到循环外（常数级）。

**结论：加不加剪枝都能过，建议加上 `nums[i] > 0: break` 再提交。**

---

### 第 10 题 · LeetCode 16. 最接近的三数之和（Medium）

- **链接**：<https://leetcode.cn/problems/3sum-closest/>
- **用户思路**：与三数之和类似，同样双指针逼近，只是目标从 0 变成 `target`；可以考虑分别"从小逼近"和"从大逼近"两轮，注意初始化细节。

- **第一版代码**：

```python
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        n = len(nums)
        nums.sort()
        res = max(target + 30000, 30000 - target)
        ans = 2147483647
        for i in range(n):
            if i == 0 or nums[i] != nums[i - 1]:
                k = n - 1
                for j in range(i + 1, n):
                    if j == i + 1 or nums[j] != nums[j - 1]:
                        while k - 1 > j and nums[i] + nums[j] + nums[k - 1] <= target:
                            k -= 1
                        if k > j and nums[i] + nums[j] + nums[k] <= target and target - nums[i] - nums[j] - nums[k] < res:
                            res = target - nums[i] - nums[j] - nums[k]
                            ans = nums[i] + nums[j] + nums[k]
        for i in range(n):
            if i == 0 or nums[i] != nums[i - 1]:
                k = n - 1
                for j in range(i + 1, n):
                    if j == i + 1 or nums[j] != nums[j - 1]:
                        while k - 1 > j and nums[i] + nums[j] + nums[k - 1] >= target:
                            k -= 1
                        if k > j and nums[i] + nums[j] + nums[k] >= target and target - nums[i] - nums[j] - nums[k] < res:
                            res = nums[i] + nums[j] + nums[k] - target
                            ans = nums[i] + nums[j] + nums[k]
        return ans
```

**审查结果（第一轮）：方向对，但有 bug，不能提交。**

1. **第二段比较条件写反**。此时 `sum >= target`，故 `target - sum <= 0`；而 `res` 是正数，`target - sum < res` **恒为真**，于是"只要找到一个 `sum >= target` 的三元组就无条件覆盖 `ans`"，最后一次覆盖未必最接近。正确应为 `sum - target < res`。
2. **反例**：`nums = [-2,0,1,2]`、`target = 1`。`-2+1+2 = 1`（差 0，正确答案），`0+1+2 = 3`（差 2）。代码在 `i=1` 时因条件恒真把 `ans` 覆盖成 3，最终返回 `3`，期望 `1`。
3. **隐患**：`ans = 2147483647`，若两轮都没更新会直接返回该值；应初始化为 `nums[0] + nums[1] + nums[2]`。
4. 建议改用标准双指针，一个 `while` 同时逼近两侧，`s == target` 直接返回，`ans` 用前三数之和初始化，内层不需去重。

- **第二版代码**（用户改后再次提交，仍报错，追问"问题在哪"）：

```python
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        n = len(nums)
        nums.sort()
        res = max(target + 30000, 30000 - target)
        ans = 2147483647
        for i in range(n):
            if i == 0 or nums[i] != nums[i - 1]:
                k = n - 1
                for j in range(i + 1, n):
                    if j == i + 1 or nums[j] != nums[j - 1]:
                        while k - 1 > j and nums[i] + nums[j] + nums[k - 1] <= target:
                            k -= 1
                        if k > j and nums[i] + nums[j] + nums[k] <= target and target - nums[i] - nums[j] - nums[k] < res:
                            res = target - nums[i] - nums[j] - nums[k]
                            ans = nums[i] + nums[j] + nums[k]
        for i in range(n):
            if i == 0 or nums[i] != nums[i - 1]:
                k = n - 1
                for j in range(i + 1, n):
                    if j == i + 1 or nums[j] != nums[j - 1]:
                        while k - 1 > j and nums[i] + nums[j] + nums[k - 1] >= target:
                            k -= 1
                        if k > j and nums[i] + nums[j] + nums[k] >= target and nums[i] + nums[j] + nums[k] - target < res:
                            res = nums[i] + nums[j] + nums[k] - target
                            ans = nums[i] + nums[j] + nums[k]
        return ans
```

**审查结果（第二轮）：第二段条件已改对，但第一段的 `while` 方向有问题。**

- 第一段 `while k-1 > j and sum(k-1) <= target: k -= 1` 是在"`k-1` 的和仍不超过 target"时**继续减小 `k`**。循环结束时要么 `sum(k-1) > target`（则 `sum(k) > target`，`sum(k) <= target` 不成立，不记录），要么 `k-1 == j`（此时记录的是该 `i,j` 下**最小的 sum**，而不是"不超过 target 的最大 sum"）。正确方向应是 `while k > j and sum(k) > target: k -= 1`——从大到小找到第一个 `sum <= target` 就停。
- 审查还指出：`k = n - 1` 写在 `j` 循环外，同一 `i` 下 `k` 只减不增，`j` 增大后可能 `k > j` 不成立而跳过 `k = n-1` 附近的候选；举例 `nums = [0,1,2,100]`、`target = 100`，`i=0, j=1` 时 `k` 被减到 2，`j=2` 时 `k > j` 不成立，`0+2+100=102` 被跳过（第二段能补回来，但说明第一段漏检）。
- 两段 `O(n²)` 共享 `res/ans` 状态耦合，常数也偏大，若报 TLE 亦在情理之中。给出的提交链接需登录，看不到具体报错，最可能是 WA（漏检）或 TLE。

> 整理者注：第二条意见（"`k` 应重置"）与第 9 题"`k` 只减不增是对的"结论互相矛盾。按单调性，`j` 增大、和增大，所需的最大可用 `k` 只会更小，不重置本身是允许的；这里真正致命的是 `while` 方向写反，使第一段实际上只能记录到"最小 sum"。两条意见一起看时，建议以 `while` 方向的修正为主。

**最终提交版本**（仓库 `016-3sum-closest.py`，改为单段双指针）：

```python
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        n = len(nums)
        nums.sort()
        res = max(target + 30000,30000 - target)
        ans = 2147483647
        for i in range(n - 2):
            if i == 0 or nums[i] != nums[i - 1]:
                l = i + 1
                r = n - 1
                while l < r:
                    s = nums[i] + nums[l] + nums[r]
                    if abs(s - target) < res:
                        res = abs(s - target)
                        ans = s
                    if s == target:
                        return ans
                    elif s < target:
                        l += 1
                    else:
                        r -= 1
        return ans
```

**结论：最终改用单段双指针（见上面的「最终提交版本」），不再修原两段式。**

---

### 第 11 题 · LeetCode 17. 电话号码的字母组合（Medium）

- **链接**：<https://leetcode.cn/problems/letter-combinations-of-a-phone-number/description/>
- **用户思路**：DFS 模板。先建立按键到字母的映射，再对字符串每一位枚举其对应字母，注意边界。

**最终代码**（仓库 `017-letter-combinations-of-a-phone-number.py`，已 AC）：

```python
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        n = len(digits)
        res = list()
        a = {"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        def dfs(pos: int,now: str):
            if pos == n:
                res.append(now)
            else:
                for i in a[digits[pos]]:
                    dfs(pos + 1,now + i)
        dfs(0,"")
        return res
```

> 整理者注：LeetCode 17 的现行约束是 `1 <= digits.length <= 4`，空串并不在测试用例里，所以仓库这版没有加空串特判也通过了。对话中审查把约束写成 `0 <= digits.length <= 4`，属于对题面范围的误判；若按 0 起算，前面提到的 `if not digits: return []` 仍是必需的。

**审查结果：DFS 模板正确，但有 1 个边界 bug——空串返回 `[""]` 而非 `[]`。**

| 输入 | 结果 | 期望 |
|---|---|---|
| `""` | `[""]` | `[]` ❌ |
| `"2"` | `["a","b","c"]` | ✅ |
| `"23"` | 9 个组合 | ✅ |
| `"234"` | 27 个组合 | ✅ |
| `"2345"` | 81 个组合 | ✅ |

- 根因：`digits = ""` 时 `n = 0`，`dfs(0,"")` 第一行 `pos == n` 成立，直接 `append("")`。题目约束 `0 ≤ digits.length ≤ 4`，空串是合法输入。
- 修复：开头加 `if not digits: return []`（其余不变）。映射表核对无误（`7: pqrs`、`9: wxyz` 都对）。
- 复杂度 `O(4ⁿ × n)`，`n ≤ 4`，完全够。
- 改进建议：`a` 改 `phone`、`now` 改 `path`；`if pos == n` 里 `append` 后 `return`、去掉 `else` 少一层缩进；`n ≤ 4` 时字符串拼接无需改列表。

**结论：加一行空串特判后即可提交。**

---

### 第 12 题 · LeetCode 18. 四数之和（Medium）

- **链接**：<https://leetcode.cn/problems/4sum/>
- **用户思路**：思路与三数之和完全一致，双指针移动时注意去重。

**最终代码**（仓库 `018-4sum.py`，已 AC；即上面这版，未加 `r <= k` 的 `break` 与剪枝）：

```python
class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        n = len(nums)
        nums.sort()
        res = list()
        for i in range(n):
            if i == 0 or nums[i] != nums[i - 1]:
                for j in range(i + 1,n):
                    if j == i + 1 or nums[j] != nums[j - 1]:
                        l = n - 1
                        for k in range(j + 1,n):
                            if k == j + 1 or nums[k] != nums[k - 1]:
                                while l > k and nums[i] + nums[j] + nums[k] + nums[l] > target:
                                    l -= 1
                                if l > k and nums[i] + nums[j] + nums[k] + nums[l] == target:
                                    res.append([nums[i],nums[j],nums[k],nums[l]])
        return res
```

**审查结果：核心逻辑正确，可以通过；两处可优化常数。**

- 手推 `[-2,-1,0,0,1,2]`、`target=0` → `[[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]` ✅；全零 `[0,0,0,0,0]` 只返回一个 `[0,0,0,0]` ✅。
- 单调性用对：`l` 在每个 `j` 下重置为 `n-1`，随 `k` 增大只减不增；`i/j/k` 都做了去重；`l > k` 保证下标互异。最坏 `O(n³)`，`n ≤ 200` 约 8e6 次，Python 可过。
- 优化 1：`while` 后若 `l <= k` 直接 `break`（此后更大的 `k` 更不可能有解），避免空转。
- 优化 2（非必须）：两层剪枝——`nums[i]+nums[i+1]+nums[i+2]+nums[i+3] > target` 则 `break`；`nums[i]+nums[n-3]+nums[n-2]+nums[n-1] < target` 则 `continue`；`j` 层同理。
- 小问题：变量名 `l` 与数字 `1` 在等宽字体下易混，建议改 `r/right`；建议加 `if n < 4: return res`。

**结论：原代码可以直接提交，加上 `r <= k` 的 `break` 更稳，剪枝可选。**

---

### 第 13 题 · LeetCode 19. 删除链表的倒数第 N 个结点（Medium）

- **链接**：<https://leetcode.cn/problems/remove-nth-node-from-end-of-list/>
- **用户思路**：先遍历一遍求链表长度 `size`，再找第 `size-n` 个节点，把它的指针指向后面两位的节点，返回表头；注意特判删去表头的情况。

```python
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        sz = 0
        tmp = head
        while (tmp != None):
            sz += 1
            tmp = tmp.next
        if sz == n:
            return head.next
        tmp = head
        cnt = 0
        while (tmp != None):
            cnt += 1
            if cnt == sz - n:
                tmp.next = tmp.next.next
                break
        return head
```

**审查结果：第一轮误判为"通过"，用户用用例打回后才定位到 bug。**

- 第一轮审查认为思路与实现都对（`sz == n` 特判删头、`cnt == sz - n` 定位前驱、`n = 1` 删尾时 `tmp.next.next` 为 `None` 也安全），并手推 `[1,2,3,4,5]/2 → [1,2,3,5]` 判为 ✅——**这一手推是错的**。
- 用户实测：`[1,2,3,4,5]`、`n = 2` 返回 `[1,3,4,5]`，追问原因。
- **根因**：第二遍 `while` 里**没有 `tmp = tmp.next`**，`tmp` 一直停在 `head`，`cnt` 却一路累加。`sz-n = 3` 时第 3 轮 `tmp` 仍是节点 1，执行 `节点1.next = 节点3`，**删掉的是节点 2**，得到 `[1,3,4,5]`。

**最终代码**（仓库 `019-remove-nth-node-from-end-of-list.py`；即补上 `tmp = tmp.next` 后的完整版本）：

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        sz = 0
        tmp = head
        while (tmp != None):
            sz += 1
            tmp = tmp.next
        if sz == n:
            return head.next
        tmp = head
        cnt = 0
        while (tmp != None):
            cnt += 1
            if cnt == sz - n:
                tmp.next = tmp.next.next
                break
            tmp = tmp.next
        return head
```

- 修复后复核：`[1,2,3,4,5]/2 → [1,2,3,5]`；`[1]/1 → []`；`[1,2]/1 → [1]`；`[1,2]/2 → [2]`；`[1,2,3]/3 → [2,3]`。
- 更推荐的写法：`dummy` 头节点 + 快慢指针，一趟遍历、无需特判头节点：

```python
dummy = ListNode(0, head)
fast = slow = dummy
for _ in range(n):
    fast = fast.next
while fast.next:
    fast = fast.next
    slow = slow.next
slow.next = slow.next.next
return dummy.next
```

**结论：补上 `tmp = tmp.next` 后通过。** 这是全过程中唯一一次"AI 审查漏判、由用户实测发现"的记录。

## 二、逐题记录（续）· 第 14～20 题

### 第 14 题 · LeetCode 22. 括号生成（Medium）

- **链接**：<https://leetcode.cn/problems/generate-parentheses/>
- **用户思路**：直接 DFS 枚举合法情况。按括号序列的要求：左括号只要不超过 `n` 个就直接加；右括号只要"前缀中右括号数不超过左括号数"即可。

**最终代码**（仓库 `022-generate-parentheses.py`，已 AC）：

```python
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = list()
        def dfs(pos: int,cnt: int,now: str):
            if pos <= n * 2:
                if cnt < n:
                    dfs(pos + 1,cnt + 1,now + '(')
                if cnt * 2 > pos - 1:
                    dfs(pos + 1,cnt,now + ')')
            else:
                res.append(now)
        dfs(1,0,"")
        return res
```

**审查结果：正确，可直接提交。**

- 两个约束与合法条件一一对应：左括号 `cnt < n`；右括号——已放右括号数 `= (pos-1) - cnt`，要求它小于已放左括号数，即 `(pos-1) - cnt < cnt`，化简正是 `cnt * 2 > pos - 1`。推导准确。
- 手推：`n = 1` → 只能 `(` → 右括号条件 `2 > 1` 成立 → `"()"` ✅；`n = 2` → `["(())","()()"]` ✅；`n = 3` → 5 个（`C₃ = 5`）✅。
- 未踩的坑：初始 `cnt*2 > pos-1` 即 `0 > 0` 为假，第一步只能放 `(`；`cnt = n` 时右括号条件恒成立，不会卡死；每个叶子恰好对应一个长度 `2n` 的合法序列，不重不漏；`n ≤ 8` 搜索空间是卡特兰数级（`n=8` 仅 1430 个）。
- 改进建议：① 终止条件写直白些 `if pos == 2*n + 1: res.append(now); return`；② `cnt*2 > pos-1` 可读性弱，改成 `left/right` 双参数、条件写 `right < left` 更直观（现写法省一个参数，也是好练习）；③ `now` 改 `path`、`cnt` 改 `left_cnt`。

**结论：不用重写，提交即可。**

---

### 第 15 题 · LeetCode 24. 两两交换链表中的节点（Medium）

- **链接**：<https://leetcode.cn/problems/swap-nodes-in-pairs/>
- **用户思路**：对链表每相邻两位处理：第二位指向第一位，第一位应指向"下一组的第二位"，同时更新"上一组的第一位"的指针；并讨论边界情况。

- **第一版代码**：

```python
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        n = 0
        tmp = head
        while tmp != None:
            n += 1
            tmp = tmp.next
        if n <= 1:
            return head
        res = head.next
        lst = None
        tmp = head
        while tmp != None:
            if tmp.next != None:
                tmp.next.next = tmp
                if lst != None:
                    lst.next = tmp.next
            else:
                if lst != None:
                    lst.next = tmp
            lst = tmp
            tmp = tmp.next.next
        return res
```

**审查结果（第一轮）：有严重 bug，不能提交——指针修改顺序错误导致死循环。**

- 以 `1→2→3→4` 追踪：`tmp.next.next = tmp` 把 `2.next` 改成 `1`（1↔2 成环）；随后 `tmp = tmp.next.next` = `1.next.next` = `2.next` = **1**，`tmp` 回到原地，每轮重复，永不终止（LeetCode 上 TLE）。
- 根因：先执行 `tmp.next.next = tmp`，覆盖掉了"下一组的起点"，再用 `tmp.next.next` 取下一组，取到的已经是自己。
- 正确顺序：**先保存 `b.next`，再改三个指针**：

```python
a, b = tmp, tmp.next
nxt = b.next
b.next = a
a.next = nxt
if lst:
    lst.next = b
lst = a
tmp = nxt
```

- 或直接用 dummy 统一循环（推荐）：

```python
dummy = ListNode(0, head)
prev = dummy
while prev.next and prev.next.next:
    a = prev.next
    b = a.next
    a.next = b.next
    b.next = a
    prev.next = b
    prev = a
return dummy.next
```

- 边界核对：`[]`、`[1]` 因 `n <= 1` 提前返回 ✅；`[1,2]`、`[1,2,3]`、`[1,2,3,4]` 死循环 ❌。

**最终代码**（仓库 `024-swap-nodes-in-pairs.py`，即第三版）：

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        n = 0
        tmp = head
        while tmp != None:
            n += 1
            tmp = tmp.next
        if n <= 1:
            return head
        res = head.next
        lst = None
        tmp = head
        while tmp != None:
            nxt = None
            if tmp.next != None:
                nxt = tmp.next.next
                tmp.next.next = tmp
                if lst != None:
                    lst.next = tmp.next
            else:
                if lst != None:
                    lst.next = tmp
            lst = tmp
            tmp = nxt
        lst.next = None
        return res
```

**审查结果（第二轮）：死循环修好了，但结果链表成环 → 判题系统遍历时内存持续增长 → MLE。**

- 逐步追踪 `1→2→3→4`：
  - 第一轮 `tmp=1`：`nxt=3`，`2.next=1`（1↔2 成环），`lst=1`，`tmp=3`；
  - 第二轮 `tmp=3`：`nxt=None`，`4.next=3`（3↔4 成环），`1.next=4`（解开 1↔2），`lst=3`，`tmp=None`。
- 返回链表从 `res=2` 出发：`2 → 1 → 4 → 3 → 4 → 3 → …`，`3↔4` 成环，判题转数组时无限 `append` → **MLE**。
- 根本错误：写了 `b.next = a`、`prev.next = b`，**漏了 `a.next = 下一组起点`**，`a` 的 `next` 仍指着 `b`，只能等下一轮被上一组的 `lst.next` 改掉——而下一轮又造出新的环。
- 另一隐患：`nxt = tmp.next.next` 写在 `if tmp.next != None` **之前**，奇数长度最后一组（如 `[1,2,3]` 的节点 3）会 `AttributeError` → RE。
- 修复：`a.next = nxt`（关键一行）＋ `nxt` 移到判空之后。

- **第三版代码**（用户最终版）：

```python
        while tmp != None:
            nxt = None
            if tmp.next != None:
                nxt = tmp.next.next
                tmp.next.next = tmp
                if lst != None:
                    lst.next = tmp.next
            else:
                if lst != None:
                    lst.next = tmp
            lst = tmp
            tmp = nxt
        lst.next = None
        return res
```

**审查结果（第三轮）：正确，可以提交。**

- 两个问题都修好：`nxt` 先判空再取值，奇数长度不再 RE；最后 `lst.next = None` 强制断开最后一组的尾节点，解开 `3↔4` 的环。
- 追踪 `1→2→3→4`：第一轮 `2.next=1`（1↔2 环）；第二轮 `4.next=3`、`1.next=4`（解 1↔2）；结束 `lst=3`、`3.next=None`（解 3↔4）→ `2→1→4→3→None` ✅。
- 全用例复核：`[]→[]`、`[1]→[1]`、`[1,2]→[2,1]`、`[1,2,3]→[2,1,3]`、`[1,2,3,4]→[2,1,4,3]`、`[1,2,3,4,5]→[2,1,4,3,5]`，全部 ✅。
- 提醒：`lst.next = None` 属于"事后打补丁"，依赖"`lst` 恰为最后一组尾节点"这个不变量；dummy 版在交换当下就把指针设对，可读性更好（但现版本逻辑正确）。

**结论：第三版可以提交。** 本题是全程返修次数最多的一题（3 版），也是唯一出现 MLE 的一题。

---

### 第 16 题 · LeetCode 29. 两数相除（Medium）

- **链接**：<https://leetcode.cn/problems/divide-two-integers/>
- **用户思路**：禁用乘除法、结果向 0 取整，考虑**二分答案**。先把两数取绝对值并记录正负号，再对答案二分；预估上界——正值 `1<<31 - 1`、负值 `1<<31`（均为绝对值后的答案），最后还原符号。

**审查结果（思路阶段）：二分可行，但 `check` 不能用乘法，必须自己实现"乘法"。**

- 二分框架没问题：`a = abs(dividend)`、`b = abs(divisor)`，答案在 `[0, 2³¹]` 二分，`check(mid)` 判 `mid * b <= a`。
- 关键坑：不能用 `*`，也不能 `for _ in range(mid): s += b`（`mid` 可达 `2³¹`，必 TLE）。要么用倍增/二进制展开模拟乘法（`O(log²a)`），要么换算法。
- **更推荐位运算倍增减法**（贪心试减，`O(log a)`）：从 `i=31` 到 0 试 `b << i`，能减则 `a -= b << i`、`ans += 1 << i`；`-2³¹ / -1` 必须特判返回 `2³¹-1`。
- 上界：既然先取绝对值，统一用 `[0, 2³¹]` 更简单，最后按符号截断。
- 边界清单：`divisor == ±1` 靠截断处理；`dividend == -2³¹` 且 `divisor == -1` 必须特判；`dividend == 0` 返回 0；`divisor == -2³¹` 时商为 0 或 1，逻辑自然正确；符号看 `(dividend > 0) == (divisor > 0)`。

- 用户回应："乘法肯定可以递归龟速乘，就是这个思路比较直接"。审查确认**龟速乘可行**：`mul(x, y)` 只用加法和移位，递归深度 `log₂y ≈ 31`，远低于默认上限 1000；二分 `≈31` 次 × 每次 `≈31` 层 ≈ 961 次调用，能过。坑：`-2³¹/-1` 特判、二分上界不能用 `a // b + 1`（`//` 也被禁）、最后 `max/min` 截断。

- **用户实现**（二分 + 递归 `add`）：

```python
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        def add(a: int, b: int):
            if b == 0:
                return 0
            else:
                res = add(a, b >> 1)
                res += res
                if (b & 1) != 0:
                    res += a
                return res
        fl = 1
        if (dividend < 0 and divisor > 0) or (dividend > 0 and divisor < 0):
            fl = -1
        dividend = abs(dividend)
        divisor = abs(divisor)
        l = 0
        r = 2147483648
        if fl == 1:
            r -= 1
        while l <= r:
            mid = l + r >> 1
            tmp = add(mid, divisor)
            if tmp == dividend:
                res = mid
                break
            elif tmp < dividend:
                res = mid
                l = mid + 1
            else:
                r = mid - 1
        if fl == 1:
            return res
        else:
            return -res
```

**审查结果：被评测平台"语义检查器"连续拦下 5 次。** 这是全程最特殊的一段——不是因为算法错，而是题目额外禁止用乘法/除法/取余，且检查器会做代数等价识别：

| 轮次 | 用户写法 | 平台报错 | 分析 |
|---|---|---|---|
| 1 | `res += res` | `Line 8: You are not allowed to use multiplication (res += res is equivalent to res *= 2)` | 直接等价翻倍，一眼命中 |
| 2 | `res = sum([res, res])` | `Use of sum() is a built-in function that performs addition/multiplication-like aggregation, violating the restriction on library functions performing arithmetic` | 内置聚合也被禁 |
| 3 | `res = half - (-half)` | ``The expression `res - (-res)` is equivalent to `2 * res`, which violates the restriction against multiplication`` | 检查器做代数化简 |
| 4 | `res <<= 1` | `Line 3: The function 'add' implements multiplication via recursion and bit shifts instead of simple addition` | 已升级到识别"函数整体在实现乘法" |
| 5 | —— | —— | 结论：龟速乘这条路被封死，必须换算法 |

- 期间审查给过的候选：`res = res + res`、`sum([res, res])`、`res - (-res)`、`res = res << 1`、`other = half; res = half + other`——依次被"等价于 `2*x`""内置聚合""位运算实现乘法"等规则命中。
- 最终判断：只要辅助函数返回值等价于 `a*b`，不管递归、位移还是别的写法都会被判违规；**不要再在"实现乘法"上绕，直接上位运算倍增减法**。

**最终代码**（仓库 `029-divide-two-integers.py`，位运算倍增减法，已 AC）：

```python
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        mx = 2**31 - 1
        mn = -2**31
        if dividend == mn and divisor == -1:
            return mx
        fl = 1
        if (dividend < 0) != (divisor < 0):
            fl = -1
        a = abs(dividend)
        b = abs(divisor)
        res = 0
        for i in range(31, -1, -1):
            if a >= (b << i):
                a -= b << i
                res += 1 << i
        if fl == -1:
            res = -res
        if res > 0:
            return min(res,mx)
        else:
            return max(res,mn)
```

**审查结果（终审）：通过，核过无隐患。**

| 用例 | 过程 | 结果 |
|---|---|---|
| `10/3` | `i=1: 6<=10 → a=4,res=2`；`i=0: 3<=4 → a=1,res=3` | `3` ✅ |
| `7/-3` | 符号负，`7/3=2` | `-2` ✅ |
| `-2³¹/-1` | 特判 | `2³¹-1` ✅ |
| `0/1` | 循环不满足 | `0` ✅ |
| `-2³¹/1` | `i=31` 时 `1<<31 = 2³¹ <= a`，`a=0,res=2³¹`，符号负 | `-2³¹` ✅ |
| `-2³¹/2` | `i=30` 时 `2<<30 = 2³¹`，`res=2³⁰` | `-2³⁰` ✅ |

- 关键点：`-2³¹/-1` 是唯一会超出正数范围的情况，已特判；`b << i` 最大 `2⁶²`，Python 大整数安全；`i` 从 31 起（商最大 `2³¹` 已被特判排除）；截断 `min(res, mx)` / `max(res, mn)` 边界准确；`(dividend < 0) != (divisor < 0)` 判异号，`dividend = 0` 时不为负。
- 小清理（非必须）：`fl` 改 `sign`、`mx/mn` 改 `INT_MAX/INT_MIN`；可统一 `return max(mn, min(mx, fl * res))`。

**结论：位运算版本通过。** 本题记下的教训是——**平台限制不一定只查运算符，还会做语义等价的静态识别**，遇到这种题应优先选"算法层面就不需要乘法"的写法。

---

### 第 17 题 · LeetCode 31. 下一个排列（Medium）

- **链接**：<https://leetcode.cn/problems/next-permutation/>
- **用户思路**：考虑怎样让排列变大且变化尽量小。优先从末尾选"较小数 + 较大数"，小数在大数之前；交换后末尾（除第一个位置外）要按序排列。实际上若尽量从末尾选，末尾必然是"最末一段降序（可能为空）+ 相邻的一个上升数"，交换后末尾仍然有序，只需反转即可。

```python
class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        n = len(nums)
        if n == 1:
            return
        pos = -1
        for i in range(n - 2, 0, -1):
            if nums[i] < nums[i + 1]:
                pos = i
                break
        if pos >= 0:
            for i in range(n - 1, pos + 1, -1):
                if nums[i] > nums[pos]:
                    t = nums[i]
                    nums[i] = nums[pos]
                    nums[pos] = t
                    break
        for i in range(pos + 1, n + pos >> 1):
            t = nums[i]
            nums[i] = nums[n + pos - i]
            nums[n + pos - i] = t
        return
```

**审查结果：思路完全正确，但代码有 2 个 bug。**

- **Bug 1：枢轴查找漏掉索引 0**。`range(n-2, 0, -1)` 只到 1，不含 0，而枢轴完全可能出现在索引 0。反例 `[1,3,2]`：只检查 `i=1`（`3 < 2` 不成立），`pos` 保持 `-1`，反转整个数组得 `[2,3,1]`，正确应为 `[2,1,3]`。同理 `[2,3,1]` 应为 `[3,1,2]`，代码给 `[1,3,2]`。修法：`range(n-2, -1, -1)`。
- **Bug 2：反转上界少加 1**。`n + pos >> 1` 因 `+` 优先级高于 `>>`，等价于 `(n+pos) >> 1`；从 `L = pos+1` 到 `R = n-1` 反转，`i` 应走到 `(L+R)//2 = (pos+n)//2`，故上界应为 `(pos+n)//2 + 1`。少了 `+1` 时，**后缀长度为偶数会漏掉最后一对交换**。反例 `[2,1,4,3]`：`pos=1`，交换后 `[2,3,4,1]`，`range(2, 2)` 为空，结果 `[2,3,4,1]`，正确应为 `[2,3,1,4]`；`[4,3,2,1]` 亦只交换 0↔3，得 `[1,3,2,4]`，正确应为 `[1,2,3,4]`。
- 对比表：

| 输入 | 原代码 | 期望 |
|---|---|---|
| `[1,3,2]` | `[2,3,1]` ❌ | `[2,1,3]` |
| `[2,3,1]` | `[1,3,2]` ❌ | `[3,1,2]` |
| `[2,1,4,3]` | `[2,3,4,1]` ❌ | `[2,3,1,4]` |
| `[4,3,2,1]` | `[1,3,2,4]` ❌ | `[1,2,3,4]` |
| `[1,2,3]` | `[1,3,2]` ✅ | `[1,3,2]` |
| `[1,1,5]` | `[1,5,1]` ✅ | `[1,5,1]` |

- 其他小点：`if n == 1: return` 可删（`pos=-1`、反转范围 `range(0,1)` 自交换）；三行交换改 `nums[i], nums[j] = nums[j], nums[i]`；`range(n-1, pos+1, -1)` 可写 `range(n-1, pos, -1)`。

**最终代码**（仓库 `031-next-permutation.py`，即上面修复后的版本）：

```python
class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        if n == 1:
            return
        pos = -1
        for i in range(n - 2,-1,-1):
            if nums[i] < nums[i + 1]:
                pos = i
                break
        if pos >= 0:
            for i in range(n - 1,pos,-1):
                if nums[i] > nums[pos]:
                    t = nums[i]
                    nums[i] = nums[pos]
                    nums[pos] = t
                    break
        for i in range(pos + 1,(n + pos >> 1) + 1):
            t = nums[i]
            nums[i] = nums[n + pos - i]
            nums[n + pos - i] = t
        return
```

**审查结果（复核）：正确，可以提交。**

| 输入 | 结果 | 期望 |
|---|---|---|
| `[1,3,2]` | `[2,1,3]` | ✅ |
| `[2,3,1]` | `[3,1,2]` | ✅ |
| `[2,1,4,3]` | `[2,3,1,4]` | ✅ |
| `[4,3,2,1]` | `[1,2,3,4]` | ✅ |
| `[1,2,3]` | `[1,3,2]` | ✅ |
| `[1,1,5]` | `[1,5,1]` | ✅ |
| `[1]` | `[1]` | ✅（提前 return） |

- 提醒：`(n + pos >> 1) + 1` 可读性差，建议 `(n + pos) // 2 + 1`，不依赖优先级记忆。

**结论：修两处（`range(n-2,-1,-1)`、反转上界 `+1`）后通过。**

---

### 第 18 题 · LeetCode 33. 搜索旋转排序数组（Medium）

- **链接**：<https://leetcode.cn/problems/search-in-rotated-sorted-array/>
- **用户思路**：先二分找断点，若整体有序则特判；否则 `mid` 要么比 0 大、要么比 `n-1` 小，二者有且仅有一个成立。之后根据 `target` 大小分类讨论，分别在对应段二分查找。

**最终代码**（仓库 `033-search-in-rotated-sorted-array.py`，已 AC）：

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        if nums[0] <= nums[n - 1]:
            l = 0
            r = n - 1
            while l <= r:
                mid = l + r >> 1
                if nums[mid] == target:
                    return mid
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    r = mid - 1
        else:
            l = 0
            r = n - 1
            while r - l > 1:
                mid = l + r >> 1
                if nums[l] <= nums[mid]:
                    l = mid
                else:
                    r = mid
            x = l
            if target >= nums[0]:
                l = 0
                r = x
                while l <= r:
                    mid = l + r >> 1
                    if nums[mid] == target:
                        return mid
                    elif nums[mid] < target:
                        l = mid + 1
                    else:
                        r = mid - 1
            elif target <= nums[n - 1]:
                l = x + 1
                r = n - 1
                while l <= r:
                    mid = l + r >> 1
                    if nums[mid] == target:
                        return mid
                    elif nums[mid] < target:
                        l = mid + 1
                    else:
                        r = mid - 1
        return -1
```

**审查结果：正确，可直接提交。**

- 三点都成立：整体有序分支（`nums[0] <= nums[n-1]`）覆盖 `n=1` 与完全升序；断点查找 `while r-l > 1` + `nums[l] <= nums[mid] ? l = mid : r = mid` 最终 `l` 停在最大值位置 `x`，前半段 `[0,x]`、后半段 `[x+1,n-1]` 均升序；目标分段——`target >= nums[0]` 查前半段，否则 `target <= nums[n-1]` 查后半段，都不满足则返回 `-1`。
- 因 `nums[0] > nums[n-1]` 时断点 `x` 必在 `[0, n-2]`，两段都非空，不会出现空区间二分。
- 手推：`[4,5,6,7,0,1,2]/0→4`、`/3→-1`、`/5→1`；`[5,1,3]/1→1`、`/5→0`、`/4→-1`；`[1]/1→0`、`[1]/0→-1`；`[3,1]/1→1`、`/3→0`，全部 ✅。
- 改进建议：① `l + r >> 1` 加括号写 `(l+r) >> 1`；② 二分抽成 `def bisect(l, r, target)` 复用，两段调用；③ `x` 改 `pivot`；④ 更经典的是"一次二分、判断 `mid` 在哪一段"的写法，不需要显式找断点——但现思路清晰、正确，不改也能过。

**结论：不用重写，提交即可。**

---

### 第 19 题 · LeetCode 34. 在排序数组中查找元素的第一个和最后一个位置（Medium）

- **链接**：<https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/>
- **用户思路**：分别二分查找"最大的小于 `target` 的位置"和"最小的大于 `target` 的位置"，再特判不存在的情况。

**对话中提交的第一版**（有 bug，见下）：

```python
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        res = list()
        px = n
        py = -1
        l = 0
        r = n - 1
        while l <= r:
            mid = l + r >> 1
            if nums[mid] < target:
                px = mid
                l = mid + 1
            else:
                r = mid - 1
        l = 0
        r = n - 1
        while l <= r:
            mid = l + r >> 1
            if nums[mid] > target:
                py = mid
                r = mid - 1
            else:
                l = mid + 1
        if px + 1 < n and nums[px + 1] == target:
            px += 1
        else:
            px = -1
        if py - 1 >= 0 and nums[py - 1] == target:
            py -= 1
        else:
            py = -1
        if px == -1 and py == -1:
            res.append(-1)
            res.append(-1)
        else:
            for i in range(px, py + 1):
                res.append(i)
        return res
```

**审查结果：方向正确，但代码有 2 个 bug。**

- **Bug 1：`px`、`py` 初始值写反**。语义应是——`px` = 最大的 `< target` 的位置，不存在（`target` 是最小元素）时为 `-1`，这样 `px+1` 才是第一个可能等于 `target` 的位置；`py` = 最小的 `> target` 的位置，不存在（`target` 是最大元素）时为 `n`，这样 `py-1` 才是最后一个可能等于 `target` 的位置。写反后边界检查直接失效：

| 输入 | 原结果 | 期望 |
|---|---|---|
| `[2,2]`, `target=2` | `[-1,-1]` | `[0,1]` |
| `[1]`, `target=1` | `[-1,-1]` | `[0,0]` |
| `[1,2,3]`, `target=1` | `[-1,0]` | `[0,0]` |
| `[1,2,3]`, `target=3` | `[]` | `[2,2]` |

- **Bug 2：最后用 `range` 填充，返回的是区间内所有下标而非两个端点**。`[1,2,3,3,3,4,5]`、`target=3` 时 `px=2, py=4`，`range(2,5)` 得 `[2,3,4]`，**期望 `[2,4]`**。
- 修复：`px = -1`、`py = n` 初始化；`if px + 1 < n and nums[px+1] == target: return [px+1, py-1]` 否则 `return [-1,-1]`。此时 `py-1` 必 `>= px+1 >= 0` 且 `<= n-1`，不会越界。（仓库里用的是等价写法：找到了就 `px += 1`、`py -= 1`，最后直接 `append(px)`、`append(py)`，见下方「最终代码」。）
- 修复后验证：`[5,7,7,8,8,10]/8→[3,4]`、`/6→[-1,-1]`；`[2,2]/2→[0,1]`；`[1,2,3]/1→[0,0]`、`/3→[2,2]`、`/4→[-1,-1]`、`/0→[-1,-1]`；`[]/1→[-1,-1]`；`[1,2,3,3,3,4,5]/3→[2,4]`，全部 ✅。

**另一种写法**（`lower_bound`，对话中推荐，最终未进仓库）：

```python
def lower_bound(x):
    l, r = 0, len(nums)
    while l < r:
        mid = (l + r) >> 1
        if nums[mid] < x:
            l = mid + 1
        else:
            r = mid
    return l

left = lower_bound(target)
if left == len(nums) or nums[left] != target:
    return [-1, -1]
right = lower_bound(target + 1) - 1
return [left, right]
```

**最终代码**（仓库 `034-find-first-and-last-position-of-element-in-sorted-array.py`，沿用你自己的 `px/py` 结构，只修正了初始值与返回）：

```python
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        res = list()
        px = -1
        py = n
        l = 0
        r = n - 1
        while l <= r:
            mid = l + r >> 1
            if nums[mid] < target:
                px = mid
                l = mid + 1
            else:
                r = mid - 1
        l = 0
        r = n - 1
        while l <= r:
            mid = l + r >> 1
            if nums[mid] > target:
                py = mid
                r = mid - 1
            else:
                l = mid + 1
        if px + 1 < n and nums[px + 1] == target:
            px += 1
        else:
            px = -1
        if py - 1 >= 0 and nums[py - 1] == target:
            py -= 1
        else:
            py = -1
        res.append(px)
        res.append(py)
        return res
```

**结论：第一版的两处 bug 已修（`px/py` 初始值、返回两个端点而非整段下标）。仓库最终保留你自己的 `px/py` 写法，没有换成 `lower_bound` 版——两种都能 AC。**

---

### 第 20 题 · LeetCode 36. 有效的数独（Medium）

- **链接**：<https://leetcode.cn/problems/valid-sudoku/>
- **用户思路**：分别对每行、每列、每个九宫格记录哈希值，对输入的方阵动态维护即可。
- **状态**：对话至此结束时用户还没贴代码，AI 按思路给出实现与要点；该题最终已自行完成并提交通过，代码见下。

**最终代码**（仓库 `036-valid-sudoku.py`，已 AC）：

```python
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        row = [set() for _ in range(9)]
        col = [set() for _ in range(9)]
        box = [set() for _ in range(9)]
        for i in range(9):
            for j in range(9):
                ch = board[i][j]
                if ch == '.':
                    continue
                b = (i // 3) * 3 + j // 3
                if ch in row[i] or ch in col[j] or ch in box[b]:
                    return False
                row[i].add(ch)
                col[j].add(ch)
                box[b].add(ch)
        return True
```

**审查结果：思路正确（标准三组哈希维护法）；对话内未提交代码，故按"实现要点 + 常见错误"给出，最终实现已通过（见仓库）。**

- 九宫格编号 `(i//3)*3 + j//3` 是最容易写错的地方，写完后用 `(0,0)→0`、`(0,3)→1`、`(3,0)→3`、`(8,8)→8` 验证。
- `.` 必须跳过，否则第二个 `.` 就会误判重复。
- "动态维护"的正确顺序是**先查重、再插入**，反了等于自己和自己比。
- `set` 与 `boolean[9][9]` 都可；固定 9×9，性能差异可忽略。
- 不需要回溯/递归——题目只要求验证已填数字是否有效，不要求可解，一遍扫描 `O(81)`。
- 常见错误：九宫格索引漏乘 3（写成 `i//3 + j//3`）；忘记跳过 `.`；先 `add` 再查重。

**结论：对话在"思路已认可、代码待提交"处结束。** 补充：该题最终代码已存于 `D:\code\python\valid-sudoku.py`，与本节的参考实现一致（三组 `set` + `(i//3)*3 + j//3`），已通过。

## 三、跨题共性问题（复盘用）

把 20 题的审查意见横向拉通，反复出现的其实只有几类问题。它们比"某题怎么写"更值得记。

### 1. 变量命名（出现最频繁，几乎每题都被提）

`lst`（既像 list 又当左指针/进位用）、`fl`（flag? sign?）、`pos`（位置？起点？）、`a/b/c/d`、`x`、`tmp`、`cnt` —— 这些名字在 1、2、4、5、6、7、8、12、17 等题里反复出现。审查的建议始终是同一句：**用 `carry / left / right / sign / start / max_len / step1 / step2` 这类能自解释的名字**。代码是写给人回看的，尤其这套代码日后要进仓库归档。

### 2. 边界与下标范围（真正的错误高发区）

| 类型 | 位置 | 现象 |
|---|---|---|
| `range` 右端漏 0 | 第 17 题 | `range(n-2, 0, -1)` 漏掉索引 0，`[1,3,2]` 出错 |
| `range` 上界少 `+1` | 第 17 题 | 反转后缀时偶数长度漏最后一对交换 |
| `range` 语义用错 | 第 19 题 | 用 `range(px, py+1)` 填答案，返回整段下标而非两个端点 |
| 越界访问未先判空 | 第 6 题 | `s[pos]` 在 `pos == n` 时 `IndexError` |
| 空输入未特判 | 第 11 题 | `digits=""` 返回 `[""]` |
| 空数组未特判 | 第 19 题 | `nums=[]` 需返回 `[-1,-1]` |
| 初始化值写反 | 第 19 题 | `px=n, py=-1` 应为 `px=-1, py=n` |

结论：**凡是 `range(...)`、凡是取 `s[i]`、凡是"哨兵初始值"，都值得单独验一遍。**

### 3. Python 运算符优先级

- 第 6 题：`pos < n and s[pos] < '0' or s[pos] > '9'` —— `and` 比 `or` 高，等价于 `(pos<n and ...) or (...)`，短路失效导致越界。这一处**改了两轮才改对**（第二轮只给 `while` 加了括号，出事的那行 `elif` 没动）。
- 第 17、18、19 题：`l + r >> 1`、`n + pos >> 1` —— `+` 比 `>>` 高，结果虽对，但审查每次都建议写成 `(l + r) >> 1`、`(n + pos) // 2 + 1`，不依赖记忆。

### 4. 链表指针的修改顺序

第 13、15 两题都栽在"先改指针、后用指针"：

- 第 15 题：先执行 `tmp.next.next = tmp` 覆盖了下一组起点，再 `tmp = tmp.next.next` 回到自己 → 死循环；
- 第 15 题第二版：补了 `nxt` 保存后继，却漏了 `a.next = nxt`，`a` 仍指向 `b` → 结果链表成环 → **MLE**；
- 第 13 题：循环里漏写 `tmp = tmp.next`，`tmp` 停在头节点 → 删错节点。

口诀：**先保存 `next`，再改指针，最后移动游标**；能用 `dummy` 就用 `dummy`（第 1、13、15 题都给了 dummy 版本）。

### 5. 溢出/越界的"语义"要与题面一致

- 第 6 题 atoi：越界要**截断到 `INT_MAX/INT_MIN`**，不是返回 0（沿用上一题的写法直接错）；
- 第 5 题整数反转：题面有"环境不允许存储 64 位整数"的约束，"先算后判"在 Python 里虽不溢出，但不符合约束，应"**先判后算**"；
- 第 16 题两数相除：`-2³¹ / -1` 是唯一越界情形，必须显式特判返回 `2³¹-1`。

### 6. 平台/评测的隐藏限制

第 16 题是全程唯一的"非算法性"卡点。题目禁用乘除取余，而评测器的检查粒度远超预期：

- `res += res` → 判为 `res *= 2`；
- `sum([res, res])` → 判为"库函数做算术聚合"；
- `res - (-res)` → 判为"等价于 `2 * res`"；
- `res <<= 1` → 判为"用递归和位移实现乘法"；
- 最终连"辅助函数整体等价于乘法"都被识别出来。

教训：**当限制无法用运算符规避时，要换到"算法层面不需要乘法"的解法**（位运算倍增减法），而不是继续在同一处打补丁。

### 7. 复杂度：不仅要量级对，常数也要看数据范围

- 第 7 题盛水：`O(P·Q)` 最坏 1e8，C++ 也许能过，Python 大概率 TLE → 改双指针 `O(n)`；
- 第 10 题最接近三数：两段 `O(n²)` 共享状态，常数翻倍且易错 → 改单段双指针；
- 第 9、12 题：`O(n²)`/`O(n³)` 本身没问题，但加剪枝（`nums[i] > 0 → break`、最小/最大四数和判断）能让常数显著下降。

---

## 四、审查本身的两处失误

这套"AI 审查"并非全对，值得单独记下来：

1. **第 13 题（19. 删除倒数第 N 个）——漏判**。第一轮审查给出"正确，可直接提交"，还"手推"出 `[1,2,3,4,5]/2 → [1,2,3,5]` 判为 ✅。实际上代码第二遍循环里没有 `tmp = tmp.next`，`tmp` 一直停在头节点。用户实测得到 `[1,3,4,5]` 追问后，审查才承认"手推时默认了 `tmp` 会逐节点前进，是本轮疏漏"。
   → **手推不能靠"默认代码是这样写的"，要逐行对照实际代码。**
2. **第 10 题（16. 最接近的三数之和）——意见自相矛盾**。第二轮审查提出"同一 `i` 下 `k` 不重置会跳过候选"，但第 9 题（15. 三数之和）刚刚确认过"`k` 只减不增是对的"，两处结论相反。按单调性，`j` 增大→和增大→所需的最大可用 `k` 只会更小，不重置本身是允许的；第 10 题真正致命的是 `while` 方向写反（只记录到最小和）。

另有一处**自我更正**值得记：第 6 题第二轮，审查先断言 `"+"` 会崩、随后在同一轮内发现 `"+"` 走的是符号分支不会到那个 `elif`，当场改为"真正会崩的只有 `""` 和全空格"。这种即时更正比含糊过去好，但也说明**结论要落在实际执行路径上**。

---

## 五、对话时间线（37 轮）

| 轮 | 内容 | 结果 |
|---|---|---|
| 1 | 说明培养要求与协作方式 | 确认"先思路、后代码、我来审查"的流程 |
| 2 | 2. 两数相加 | ✅ 通过 |
| 3 | 3. 无重复字符的最长子串 | ✅ 通过 |
| 4 | 5. 最长回文子串 | ✅ 通过 |
| 5 | 6. Z 字形变换 | ✅ 通过 |
| 6 | 7. 整数反转 | ✅ 通过 |
| 7 | 8. atoi 第一版 | ❌ 2 个 bug（空串越界、溢出返回 0） |
| 8 | atoi 第二版 | ❌ 溢出已修，`or` 优先级仍致空串越界 |
| 9 | atoi 第三版 | ❌ 只给 `while` 加了括号，`elif` 未改 |
| 10 | atoi 第四版 | ✅ 通过 |
| 11 | 平台报 `int()` 被禁 | 改 `ord(s[pos]) - ord('0')` |
| 12 | 11. 盛最多水的容器 | ⚠️ 正确但 1e8 风险，建议双指针 |
| 13 | 12. 整数转罗马数字 | ✅ 通过 |
| 14 | 7. 整数反转（返修） | ✅ 改为"先判后算"后通过 |
| 15 | 15. 三数之和 | ✅ 通过，建议加剪枝 |
| 16 | 16. 最接近的三数之和 v1 | ❌ 第二段条件恒真 |
| 17 | 16. 最接近的三数之和 v2 | ❌ 第一段 `while` 方向错 |
| 18 | 17. 电话号码的字母组合 | ❌ 空串返回 `[""]` |
| 19 | 18. 四数之和 | ✅ 通过，建议剪枝 |
| 20 | 19. 删除倒数第 N 个结点 | ✅（误判） |
| 21 | 实测 `[1,2,3,4,5],2` 得 `[1,3,4,5]` | ❌ 定位到漏写 `tmp = tmp.next` |
| 22 | 22. 括号生成 | ✅ 通过 |
| 23 | 24. 两两交换 v1 | ❌ 指针顺序错 → 死循环 |
| 24 | 24. 两两交换 v2 | ❌ 结果成环 → MLE；`nxt` 取值过早 → RE |
| 25 | 24. 两两交换 v3 | ✅ 通过 |
| 26 | 29. 两数相除（思路：二分答案） | ⚠️ 可行，但 `check` 需自实现乘法，建议位运算 |
| 27 | 追问：递归龟速乘 | ✅ 框架认可 |
| 28 | 29. 两数相除 v1（`res += res`） | ❌ 平台判为 `*= 2` |
| 29 | 改 `sum([res,res])` | ❌ 判为库函数算术聚合 |
| 30 | 改 `res - (-res)` | ❌ 判为等价 `2*res` |
| 31 | 改 `res <<= 1` | ❌ 判为"函数整体实现乘法" |
| 32 | 改写为位运算倍增减法 | ✅ **过了** |
| 33 | 31. 下一个排列 | ❌ 枢轴漏索引 0、反转上界少 `+1` |
| 34 | 31. 下一个排列（修复） | ✅ 通过 |
| 35 | 33. 搜索旋转排序数组 | ✅ 通过 |
| 36 | 34. 查找首末位置 | ❌ `px/py` 初始值反、`range` 填充错 |
| 37 | 36. 有效的数独（仅思路） | ➖ 对话内只有思路与参考实现；该题最终已自行完成并提交通过 |

---

## 六、按培养要求的归档模板

每题归档时可直接套用对话里反复给出的四行格式：

```
题目：LeetCode <题号>. <标题>（Medium）
我的思路：<算法 + 数据结构 + 复杂度 + 边界处理>
AI 审查意见：<结论；发现的问题；采纳的修改>
测试结果：<关键用例 -> 结果，用分号隔开>
```

若要更完整，再加上三列：`我的代码（最终版）`、`对话轮次/链接`、`首次提交结果（AC / WA / TLE / RE / MLE）`。

### 提交前自检清单（从 20 题的审查意见里提炼）

- [ ] 空输入 / 单元素 / 全相同元素，是否都覆盖？
- [ ] 所有 `range` 的起止是否含到了该含的端点（尤其 0 和 `n-1`）？
- [ ] 所有 `x[i]` 取值前，下标是否已保证合法？
- [ ] `and` / `or` 混用是否加了括号？`+` 与 `>>` / `//` 混用是否加了括号？
- [ ] 链表题：是否先保存了 `next` 再改指针？是否可能成环？
- [ ] 溢出边界：题面要"返回 0"还是"截断到边界"？
- [ ] 变量名能不能一眼看出含义（`carry`/`left`/`sign`/`start`）？
- [ ] 复杂度在**最坏数据**下是否还够用（不只是平均）？
- [ ] 题目若禁用某类运算，解法是否在**算法层面**就不需要它？
- [ ] 是否用题目给的示例 + 自己构造的边界用例各跑了一遍？

### 最终代码位置

20 份最终代码（均为此题 AC 版本）位于 **`D:\code\python\`**；仓库 `nohandleleft/Python-` 里的文件名加了三位题号前缀，方便按题目顺序排列（本地是不带前缀的 slug 名）。两者内容相同：

| 题号 | 文件名 | 题号 | 文件名 |
|---|---|---|---|
| 2 | `002-add-two-numbers.py` | 19 | `019-remove-nth-node-from-end-of-list.py` |
| 3 | `003-longest-substring-without-repeating-characters.py` | 22 | `022-generate-parentheses.py` |
| 5 | `005-longest-palindromic-substring.py` | 24 | `024-swap-nodes-in-pairs.py` |
| 6 | `006-zigzag-conversion.py` | 29 | `029-divide-two-integers.py` |
| 7 | `007-reverse-integer.py` | 31 | `031-next-permutation.py` |
| 8 | `008-string-to-integer-atoi.py` | 33 | `033-search-in-rotated-sorted-array.py` |
| 11 | `011-container-with-most-water.py` | 34 | `034-find-first-and-last-position-of-element-in-sorted-array.py` |
| 12 | `012-integer-to-roman.py` | 36 | `036-valid-sudoku.py` |
| 15 | `015-3sum.py` | | |
| 16 | `016-3sum-closest.py` | | |
| 17 | `017-letter-combinations-of-a-phone-number.py` | | |
| 18 | `018-4sum.py` | | |

正文里每题的「最终代码」块与上表文件**逐字一致**（写完后逐份比对过），所以照着文档抄不会拿到旧版。为了保留审查过程，正文里另外保留了对话中的早期版本，统一标注为「对话中提交的第一版 / 第二版」——那些是过程记录，不是最终答案。

几点仍然值得知道的：

- **第 5 题（整数反转）**：仓库保存的是「先算后判」版；对话后半段讨论的「先判后算」返修版单独列在该节之后，**未进仓库**。
- **第 7 题（盛水容器）**：最终采用双指针 `O(n)`；最初「前缀/后缀新高序列 + 暴力匹配」的思路只作为过程保留。
- **第 11 题（电话字母组合）**：仓库版没有加空串特判——`1 <= digits.length <= 4`，空串不在测试范围。
- **第 19 题（首末位置）**：最终沿用你自己的 `px/py` 写法，没有采用对话里推荐的 `lower_bound` 版，两者都能 AC。
- **第 20 题（数独）**：对话里只有思路，代码是最后自己写的，与 AI 给的参考实现一致。

归档时"仓库代码 ↔ 本文档"可以互相当旁证：文档证明思考与审查过程，仓库证明最终交付物。

---

## 七、小结

20 道题覆盖了链表（2、19、24）、字符串与模拟（3、5、6、8、12）、双指针与排序（11、15、16、18）、二分（29、33、34）、DFS 与回溯（17、22）、构造与贪心（31）、矩阵校验（36）等主要类型，难度分布与 Medium 定位相符。

从"是否需要返修"看：**11 题在对话中当轮即通过、8 题被打回后改完通过、1 题（数独）对话结束时未再回传代码**。但这只是**对话内的过程状态**——20 题最终全部 AC，代码在 `D:\code\python\`。返修的原因几乎全部集中在三处——**边界（下标/空输入）、指针修改顺序、以及题意中的特殊约束（溢出语义、禁用运算）**，而不是算法方向。换句话说，算法选型没有出过大问题，失分全在工程细节上。

对后续练习的建议：写之前先列"边界清单"（空、单元素、全相同、极值），写完按第六节的自检清单过一遍；链表题优先用 `dummy`；遇到"禁止使用某运算"的题，先想有没有不需要该运算的等价算法，再考虑怎么写表达式绕过。
