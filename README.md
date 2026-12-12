# Basic-Research-Training · LeetCode 20 题（Python）

本仓库是本科科研训练（[STAIR-BUPT/Basic-Research-Training](https://github.com/STAIR-BUPT/Basic-Research-Training)）中 LeetCode 练习部分的交付物，**20 道 Medium 全部 AC 通过**。

做法遵循培养方案的要求：**先独立撰写解题思路，再由 AI 审查思路与代码**，不直接让 AI 读题生成代码。每题保留"我的思路 → 审查意见 → 修正过程 → 最终代码"的完整链条，汇总在整理稿里。

## 文件说明

```
.
├── 002-add-two-numbers.py … 036-valid-sudoku.py   20 道题的最终 AC 代码
├── LeetCode中等20题-思路与审查整理.md              20 题的思路、审查记录与复盘（1764 行）
└── 原始对话链接.txt                                 与 AI 的交互对话存档链接
```

- 文件名 = **三位 LeetCode 题号前缀 + 英文 slug**，按题号排序；缺号（如 004、009）表示该题未收录。
- 每个 `.py` 只含 LeetCode 提交的 `class Solution`，可直接粘进题目页面提交；`ListNode` 等结构由平台提供，其定义写在文件顶部注释里。
- 代码使用 `list[int]`、`X | None` 语法，需 **Python 3.10+**。

## 题目清单

| # | 题号 | 题目 | 核心算法 | 复杂度 | 文件 |
|---|---|---|---|---|---|
| 1 | 2 | [两数相加](https://leetcode.cn/problems/add-two-numbers/) | 链表逐位相加 + 进位 | `O(max(m,n))` | `002-add-two-numbers.py` |
| 2 | 3 | [无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) | 滑动窗口 + 集合 | `O(n)` | `003-longest-substring-without-repeating-characters.py` |
| 3 | 5 | [最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring/) | 中心扩展（奇偶分开） | `O(n²)` | `005-longest-palindromic-substring.py` |
| 4 | 6 | [Z 字形变换](https://leetcode.cn/problems/zigzag-conversion/) | 按行取字符，双步长交替 | `O(n)` | `006-zigzag-conversion.py` |
| 5 | 7 | [整数反转](https://leetcode.cn/problems/reverse-integer/) | 逐位取模反转 + 越界判断 | `O(log x)` | `007-reverse-integer.py` |
| 6 | 8 | [字符串转换整数 atoi](https://leetcode.cn/problems/string-to-integer-atoi/) | 状态机模拟 | `O(n)` | `008-string-to-integer-atoi.py` |
| 7 | 11 | [盛最多水的容器](https://leetcode.cn/problems/container-with-most-water/) | 双指针收缩 | `O(n)` | `011-container-with-most-water.py` |
| 8 | 12 | [整数转罗马数字](https://leetcode.cn/problems/integer-to-roman/) | 按位四分支枚举 | `O(1)` | `012-integer-to-roman.py` |
| 9 | 15 | [三数之和](https://leetcode.cn/problems/3sum/) | 排序 + 双指针 + 去重 | `O(n²)` | `015-3sum.py` |
| 10 | 16 | [最接近的三数之和](https://leetcode.cn/problems/3sum-closest/) | 排序 + 单段双指针 | `O(n²)` | `016-3sum-closest.py` |
| 11 | 17 | [电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) | DFS 回溯 | `O(4ⁿ·n)` | `017-letter-combinations-of-a-phone-number.py` |
| 12 | 18 | [四数之和](https://leetcode.cn/problems/4sum/) | 排序 + 三层枚举 + 双指针 | `O(n³)` | `018-4sum.py` |
| 13 | 19 | [删除链表的倒数第 N 个结点](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/) | 两遍遍历求长度 | `O(L)` | `019-remove-nth-node-from-end-of-list.py` |
| 14 | 22 | [括号生成](https://leetcode.cn/problems/generate-parentheses/) | DFS 按合法性约束枚举 | 卡特兰数 | `022-generate-parentheses.py` |
| 15 | 24 | [两两交换链表中的节点](https://leetcode.cn/problems/swap-nodes-in-pairs/) | 逐对交换指针 | `O(n)` | `024-swap-nodes-in-pairs.py` |
| 16 | 29 | [两数相除](https://leetcode.cn/problems/divide-two-integers/) | 位运算倍增减法（禁乘除） | `O(log a)` | `029-divide-two-integers.py` |
| 17 | 31 | [下一个排列](https://leetcode.cn/problems/next-permutation/) | 找枢轴 + 交换 + 反转后缀 | `O(n)` | `031-next-permutation.py` |
| 18 | 33 | [搜索旋转排序数组](https://leetcode.cn/problems/search-in-rotated-sorted-array/) | 二分找断点 + 分段二分 | `O(log n)` | `033-search-in-rotated-sorted-array.py` |
| 19 | 34 | [查找元素首末位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/) | 两次二分定左右边界 | `O(log n)` | `034-find-first-and-last-position-of-element-in-sorted-array.py` |
| 20 | 36 | [有效的数独](https://leetcode.cn/problems/valid-sudoku/) | 行/列/宫三组集合维护 | `O(81)` | `036-valid-sudoku.py` |

覆盖类型：链表 3 题、字符串 4 题、双指针与排序 4 题、二分 2 题、位运算 1 题、DFS/回溯 2 题、构造与枚举 2 题、模拟 2 题。

## 整理稿里有什么

[`LeetCode中等20题-思路与审查整理.md`](LeetCode中等20题-思路与审查整理.md) 是本次练习的完整记录，不是简单的题解集合：

- **每题三段**：我的思路 → 审查结果（含逐用例手推表）→ 最终结论，代码区分「最终代码（本仓库文件）」与「对话中提交的第一版/第二版」（后者用于留证审查过程）；
- **过程复盘**：跨题共性问题（变量命名、`range` 边界、`and/or` 优先级、链表指针顺序、溢出语义、平台对运算的限制）、审查本身的两处误判、37 轮对话时间线；
- **可复用清单**：提交前自检 10 条。

结果分布：**11 题当轮即通过，8 题被打回后改对，1 题（36 数独）在对话结束后自行完成**。文档中出现的 ❌ / ⚠️ 标记均为"对话当轮结论"，不代表最终状态。

## 交互存档

- 对话链接：<https://chat.deepseek.com/share/gdn4d659gmdt0j6vty>
- 同内容备份：`原始对话链接.txt`（培养方案要求归档与 AI 的交互链接）

## 说明

代码为 LeetCode 提交版本，未经额外封装，不含测试用例与 `main` 入口——题目约束、输入输出格式以 LeetCode 页面为准。
