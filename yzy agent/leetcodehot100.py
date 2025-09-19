from typing import List
# 1. 两数之和
# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         n = len(nums)
#         for i in range(n):
#             for j in range(i + 1, n):
#                 if nums[i] + nums[j] == target:
#                     return [i, j]
        
#         return []

# #2 字母异位词分组
# class Solution:
#     def groupAnagrams(self, strs1: List[str]) -> List[List[str]]:
#         mp = collections.defaultdict(list)

#         for st in strs1:
#             key = "".join(sorted(st))
#             mp[key].append(st)
        
#         return list(mp.values())
# # 3最长连续序列 给定一个未排序的整数数组 nums ，找出数字连续的最长序列（不要求序列元素在原数组中连续）的长度。
# # 请你设计并实现时间复杂度为 O(n) 的算法解决此问题。
# class Solution:
#     def longestConsecutive(self, nums: List[int]) -> int:
#         ans = 0
#         st = set(nums)  # 把 nums 转成哈希集合
#         for x in st:  # 遍历哈希集合
#             if x - 1 in st:
#                 continue
#             # x 是序列的起点
#             y = x + 1
#             while y in st:  # 不断查找下一个数是否在哈希集合中
#                 y += 1
#             # 循环结束后，y-1 是最后一个在哈希集合中的数
#             ans = max(ans, y - x)  # 从 x 到 y-1 一共 y-x 个数
#         return ans
#4 移动零给定一个数组 nums，编写一个函数将所有 0 移动到数组的末尾，同时保持非零元素的相对顺序。
#请注意 ，必须在不复制数组的情况下原地对数组进行操作。
# class Solution:
#     def moveZeroes(self, nums: List[int]) -> None:
#         # stack_size 既表示栈的大小，也表示下一个非零元素要放入的位置（栈顶索引+1）
#         stack_size = 0
        
#         # 第一遍遍历：把所有非零元素"压入栈"
#         for x in nums:
#             # 如果元素非零（x != 0）
#             if x:
#                 # 把非零元素放到栈顶位置
#                 nums[stack_size] = x
#                 # 栈大小加1（栈顶后移）
#                 stack_size += 1
        
#         # 第二遍遍历：从栈顶位置到数组末尾，全部补0
#         for i in range(stack_size, len(nums)):
#             nums[i] = 0

#5 盛最多水的容器 给定一个长度为 n 的整数数组 height 。有 n 条垂线，第 i 条线的两个端点是 (i, 0) 和 (i, height[i]) 。
# 找出其中的两条线，使得它们与 x 轴共同构成的容器可以容纳最多的水。
# 返回容器可以储存的最大水量。
# 说明：你不能倾斜容器。
# class Solution:
#     def maxArea(self, height: List[int]) -> int:
#         # 初始化双指针：i指向数组起始位置（最左端），j指向数组结束位置（最右端）
#         # res用于存储最大面积，初始化为0
#         i, j, res = 0, len(height) - 1, 0
#         # 当左指针小于右指针时，继续循环（两指针相遇时结束）
#         while i < j:
#             # 计算当前左右指针形成的容器的面积，并更新最大面积
#             # 容器的宽度是两指针之间的距离：j - i
#             # 容器的高度由较矮的一边决定（短板效应）：min(height[i], height[j])
#             # 如果左边的高度比右边矮，以左边高度为容器高度
#             if height[i] < height[j]:
#                 # 计算当前面积并与历史最大面积比较，取较大值
#                 res = max(res, height[i] * (j - i))
#                 # 左指针右移（尝试寻找更高的左边，以获得更大面积）
#                 i += 1
#             # 否则（右边高度小于等于左边），以右边高度为容器高度
#             else:
#                 # 计算当前面积并与历史最大面积比较，取较大值
#                 res = max(res, height[j] * (j - i))
#                 # 右指针左移（尝试寻找更高的右边，以获得更大面积）
#                 j -= 1
#         # 返回最大面积
#         return res

# 6三数之和 给你一个整数数组 nums ，判断是否存在三元组 [nums[i], nums[j], nums[k]] 满足 i != j、i != k 且 j != k ，同时还满足 nums[i] + nums[j] + nums[k] == 0 。请你返回所有和为 0 且不重复的三元组。
# 注意：答案中不可以包含重复的三元组。
# class Solution:
#     def threeSum(self, nums: List[int]) -> List[List[int]]:
        
#         n=len(nums)
#         res=[]
#         if(not nums or n<3):
#             return []
#         nums.sort()
#         res=[]
#         for i in range(n):
#             if(nums[i]>0):
#                 return res
#             if(i>0 and nums[i]==nums[i-1]):
#                 continue
#             L=i+1
#             R=n-1
#             while(L<R):
#                 if(nums[i]+nums[L]+nums[R]==0):
#                     res.append([nums[i],nums[L],nums[R]])
#                     while(L<R and nums[L]==nums[L+1]):
#                         L=L+1
#                     while(L<R and nums[R]==nums[R-1]):
#                         R=R-1
#                     L=L+1
#                     R=R-1
#                 elif(nums[i]+nums[L]+nums[R]>0):
#                     R=R-1
#                 else:
#                     L=L+1
#         return res

# # 调用示例
# if __name__ == "__main__":
#     # 创建 Solution 实例
#     solu = Solution()
    
#     # 测试用例 1：标准输入
#     nums1 = [-1, 0, 1, 2, -1, -4]
#     result1 = solu.threeSum(nums1)
#     print("测试用例 1 结果：", result1)  # 输出：[[-1, -1, 2], [-1, 0, 1]]

# 7 无重复字符的最长子串  给定一个字符串 s ，请你找出其中不含有重复字符的 最长 子串 的长度。
# class Solution:
#     def lengthOfLongestSubstring(self, s: str) -> int:
#         # 初始化：
#         # dic：哈希表，键为字符，值为该字符最后一次出现的索引
#         # res：记录最长无重复子串的长度，初始为0
#         # i：滑动窗口的左边界，初始为-1（表示窗口在字符串左侧外部）
#         dic, res, i = {}, 0, -1
#         # j：滑动窗口的右边界，从0开始遍历字符串的每个字符
#         for j in range(len(s)):
#             # 若当前字符 s[j] 已在哈希表中（说明出现重复）
#             if s[j] in dic:
#                 # 更新左指针 i：取「该字符上一次出现的索引」和「当前左指针 i」的最大值
#                 # 确保 i 始终在右侧，避免窗口包含重复字符
#                 i = max(dic[s[j]], i)
#             # 将当前字符 s[j] 的索引 j 存入哈希表（更新为最后一次出现的位置）
#             dic[s[j]] = j
            
#             # 计算当前窗口长度（j - i），并更新最长长度 res
#             res = max(res, j - i)
#         # 返回最长无重复子串的长度
#         return res

#8 找到字符串中所有字母异位词 给定两个字符串 s 和 p，找到 s 中所有 p 的 异位词 的子串，返回这些子串的起始索引。不考虑答案输出的顺序。
# # 请使用 Python3 提交代码！Python2 已经被淘汰了
# class Solution:
#     def findAnagrams(self, s: str, p: str) -> List[int]:
#         ans = []
#         cnt_p = Counter(p)  # 统计 p 的每种字母的出现次数
#         cnt_s = Counter()  # 统计 s 的长为 len(p) 的子串 s' 的每种字母的出现次数
#         for right, c in enumerate(s):
#             cnt_s[c] += 1  # 右端点字母进入窗口
#             left = right - len(p) + 1
#             if left < 0:  # 窗口长度不足 len(p)
#                 continue
#             if cnt_s == cnt_p:  # s' 和 p 的每种字母的出现次数都相同
#                 ans.append(left)  # s' 左端点下标加入答案
#             cnt_s[s[left]] -= 1  # 左端点字母离开窗口
#         return ans
# # 输入: s = "cbaebabacd", p = "abc"
# #9 和为k的子数组给你一个整数数组 nums 和一个整数 k ，请你统计并返回 该数组中和为 k 的子数组的个数 。
# # 子数组是数组中元素的连续非空序列。
# class Solution:
#     def subarraySum(self, nums: List[int], k: int) -> int:
#         s = [0] * (len(nums) + 1)
#         for i, x in enumerate(nums):
#             s[i + 1] = s[i] + x 

#         ans = 0
#         cnt = defaultdict(int)
#         for sj in s:
#             ans += cnt[sj - k]
#             cnt[sj] += 1
#         return ans

#10 滑动窗口最大值 给你一个整数数组 nums，有一个大小为 k 的滑动窗口从数组的最左侧移动到数组的最右侧。你只可以看到在滑动窗口内的 k 个数字。滑动窗口每次只向右移动一位。
# class Solution:
#     def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
#         deque = collections.deque()
#         res, n = [], len(nums)
#         for i, j in zip(range(1 - k, n + 1 - k), range(n)):
#             # 删除 deque 中对应的 nums[i-1]
#             if i > 0 and deque[0] == nums[i - 1]:
#                 deque.popleft()
#             # 保持 deque 递减
#             while deque and deque[-1] < nums[j]:
#                 deque.pop()
#             deque.append(nums[j])
#             # 记录窗口最大值
#             if i >= 0:
#                 res.append(deque[0])
#         return res

# #11 最小字符串 给你一个字符串 s 、一个字符串 t 。返回 s 中涵盖 t 所有字符的最小子串。如果 s 中不存在涵盖 t 所有字符的子串，则返回空字符串 "" 。
# # 请选择 Python3 提交代码，而不是 Python
# class Solution:
#     def minWindow(self, s: str, t: str) -> str:
#         cnt_s = Counter()  # s 子串字母的出现次数
#         cnt_t = Counter(t)  # t 中字母的出现次数

#         ans_left, ans_right = -1, len(s)
#         left = 0
#         for right, c in enumerate(s):  # 移动子串右端点
#             cnt_s[c] += 1  # 右端点字母移入子串
#             while cnt_s >= cnt_t:  # 涵盖
#                 if right - left < ans_right - ans_left:  # 找到更短的子串
#                     ans_left, ans_right = left, right  # 记录此时的左右端点
#                 cnt_s[s[left]] -= 1  # 左端点字母移出子串
#                 left += 1               
#         return "" if ans_left < 0 else s[ans_left: ans_right + 1]

# 12最大子数组和，给你一个整数数组 nums ，请你找出一个具有最大和的连续子数组（子数组最少包含一个元素），返回其最大和。子数组是数组中的一个连续部分。
# class Solution:
#     def maxSubArray(self, nums: List[int]) -> int:
#         size = len(nums)
#         if size == 0:
#             return 0
#         dp = [0 for _ in range(size)]

#         dp[0] = nums[0]
#         for i in range(1, size):
#             if dp[i - 1] >= 0:
#                 dp[i] = dp[i - 1] + nums[i]
#             else:
#                 dp[i] = nums[i]
#         return max(dp)

# 13 合并区间 以数组 intervals 表示若干个区间的集合，其中单个区间为 intervals[i] = [starti, endi]。
# 请你合并所有重叠的区间，并返回 一个不重叠的区间数组，该数组需恰好覆盖输入中的所有区间 。
# class Solution:
#     def merge(self, intervals: List[List[int]]) -> List[List[int]]:
#         # 步骤1：按区间的左端点从小到大排序（关键操作）
#         # 例如 [[2,6],[1,3]] 排序后变为 [[1,3],[2,6]]
#         intervals.sort(key=lambda p: p[0])  # p[0] 表示区间的左端点
        
#         ans = []  # 存储合并后的结果区间
        
#         # 步骤2：遍历每个区间，判断是否需要合并
#         for p in intervals:
#             # 情况1：如果结果列表不为空，且当前区间p与ans中最后一个区间重叠
#             # 重叠条件：p的左端点 <= ans最后一个区间的右端点
#             if ans and p[0] <= ans[-1][1]:
#                 # 合并：更新ans最后一个区间的右端点为两者的最大值
#                 # 例如 ans最后是[1,3]，p是[2,6] → 合并后右端点取max(3,6)=6 → [1,6]
#                 ans[-1][1] = max(ans[-1][1], p[1])
#             else:
#                 # 情况2：结果列表为空，或当前区间与ans最后一个区间不重叠
#                 # 直接将当前区间加入结果列表
#                 ans.append(p)
        
#         return ans  # 返回合并后的区间列表

# #14 轮换数组 给定一个整数数组 nums，将数组中的元素向右轮转 k 个位置，其中 k 是非负数。
# class Solution:
#     def rotate(self, nums: List[int], k: int) -> None:
#         # 定义一个辅助函数：反转数组中从索引i到j的元素（原地反转）
#         def reverse(i: int, j: int) -> None:
#             # 当左指针i < 右指针j时，交换两者元素，并移动指针
#             while i < j:
#                 nums[i], nums[j] = nums[j], nums[i]  # 交换元素
#                 i += 1  # 左指针右移
#                 j -= 1  # 右指针左移

#         n = len(nums)  # 获取数组长度
#         k %= n  # 关键优化：轮转k次等价于轮转k%n次（避免k大于n时的无效轮转）
#                 # 例如n=7，k=10 → 10%7=3，轮转10次和3次结果相同

#         # 第一步：反转整个数组（索引0到n-1）
#         reverse(0, n - 1)
#         # 第二步：反转前k个元素（索引0到k-1）
#         reverse(0, k - 1)
#         # 第三步：反转剩余元素（索引k到n-1）
#         reverse(k, n - 1)

#14 给你一个整数数组 nums，返回 数组 answer ，其中 answer[i] 等于 nums 中除 nums[i] 之外其余各元素的乘积 。
#题目数据 保证 数组 nums之中任意元素的全部前缀元素和后缀的乘积都在  32 位 整数范围内。
#请 不要使用除法，且在 O(n) 时间复杂度内完成此题。
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # 初始化结果数组ans，长度与nums相同，所有元素初始为1
        ans, tmp = [1] * len(nums), 1
        
        # 第一次遍历：计算每个元素左侧所有元素的乘积（下三角）
        # i从1开始（因为ans[0]左侧没有元素，乘积为1）
        for i in range(1, len(nums)):
            # ans[i] = 前i-1个元素的乘积（即ans[i-1] × nums[i-1]）
            # 例如i=1时，ans[1] = ans[0] × nums[0] = 1 × nums[0]（nums[0]的乘积）
            ans[i] = ans[i - 1] * nums[i - 1]
        
        # 第二次遍历：计算每个元素右侧所有元素的乘积（上三角），并与左侧乘积相乘
        # i从倒数第二个元素开始（因为最后一个元素右侧没有元素，乘积为1）
        for i in range(len(nums) - 2, -1, -1):
            # tmp记录右侧元素的乘积：从右往左累乘
            tmp *= nums[i + 1]
            # ans[i] = 左侧乘积 × 右侧乘积（tmp）
            ans[i] *= tmp
        
        return ans

#15矩阵置零 给定一个 m x n 的矩阵，如果一个元素为 0 ，则将其所在行和列的所有元素都设为 0 。请使用 原地 算法。
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        # 1. 获取矩阵的行数和列数
        row = len(matrix)          # 行数（matrix有多少个子列表）
        col = len(matrix[0])       # 列数（第一个子列表的长度，假设矩阵非空）
        
        # 2. 创建两个集合，分别记录需要置零的行和列
        row_zero = set()  # 存储所有含0的行索引
        col_zero = set()  # 存储所有含0的列索引
        
        # 3. 第一次遍历：标记含0的行和列
        for i in range(row):       # 遍历每一行（i是行索引）
            for j in range(col):   # 遍历当前行的每一列（j是列索引）
                if matrix[i][j] == 0:  # 发现0元素
                    row_zero.add(i)    # 记录该行需要置零
                    col_zero.add(j)    # 记录该列需要置零
        
        # 4. 第二次遍历：根据标记置零
        for i in range(row):
            for j in range(col):
                # 如果当前行在row_zero中，或当前列在col_zero中
                if i in row_zero or j in col_zero:
                    matrix[i][j] = 0  # 置为0

#15螺旋矩阵 给你一个 m 行 n 列的矩阵 matrix ，请按照顺时针螺旋顺序 ，返回矩阵中的所有元素。
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        # 边界条件：如果矩阵为空，直接返回空列表
        if not matrix:
            return []
        # 初始化边界变量：
        # l: 左边界（初始为第0列）
        # r: 右边界（初始为最后一列）
        # t: 上边界（初始为第0行）
        # b: 下边界（初始为最后一行）
        # res: 存储结果的列表
        l, r, t, b, res = 0, len(matrix[0]) - 1, 0, len(matrix) - 1, []
        # 无限循环，通过边界收缩控制遍历范围，直到所有元素都被访问
        while True:
            # 1. 从左到右遍历上边界所在行
            # 遍历范围：从左边界l到右边界r（包含r）
            for i in range(l, r + 1):
                res.append(matrix[t][i])  # 将上边界行的元素加入结果
            t += 1  # 上边界向下收缩一行（当前行已遍历完）
            if t > b:  # 如果上边界超过下边界，说明所有元素已遍历
                break
            # 2. 从上到下遍历右边界所在列
            # 遍历范围：从上边界t到下边界b（包含b）
            for i in range(t, b + 1):
                res.append(matrix[i][r])  # 将右边界列的元素加入结果
            r -= 1  # 右边界向左收缩一列（当前列已遍历完）
            if l > r:  # 如果左边界超过右边界，说明所有元素已遍历
                break
            
            # 3. 从右到左遍历下边界所在行
            # 遍历范围：从右边界r到左边界l（包含l），注意步长为-1（反向遍历）
            for i in range(r, l - 1, -1):
                res.append(matrix[b][i])  # 将下边界行的元素加入结果
            b -= 1  # 下边界向上收缩一行（当前行已遍历完）
            if t > b:  # 如果上边界超过下边界，说明所有元素已遍历
                break
            
            # 4. 从下到上遍历左边界所在列
            # 遍历范围：从下边界b到上边界t（包含t），注意步长为-1（反向遍历）
            for i in range(b, t - 1, -1):
                res.append(matrix[i][l])  # 将左边界列的元素加入结果
            l += 1  # 左边界向右收缩一列（当前列已遍历完）
            if l > r:  # 如果左边界超过右边界，说明所有元素已遍历
                break
        
        # 返回螺旋遍历的结果
        return res

#15 旋转图像 给定一个 n × n 的二维矩阵 matrix 表示一个图像。请你将图像顺时针旋转 90 度。
#你必须在 原地 旋转图像，这意味着你需要直接修改输入的二维矩阵。请不要 使用另一个矩阵来旋转图像。
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)  # 获取矩阵的边长（n×n矩阵）
        
        # 深拷贝：将原矩阵完整复制到tmp中（tmp是原矩阵的“备份”）
        # 为什么用深拷贝？因为matrix是二维列表，普通赋值（tmp=matrix）会导致修改tmp时同步修改matrix
        tmp = copy.deepcopy(matrix)
        
        # 双重循环：遍历原矩阵的每个元素，计算旋转后的新位置并赋值
        for i in range(n):          # 遍历原矩阵的每一行（i是原行索引）
            for j in range(n):      # 遍历当前行的每一列（j是原列索引）
                # 旋转公式：原位置(i,j)的元素 → 新位置(j, n-1-i)
                matrix[j][n - 1 - i] = tmp[i][j]

#15 搜索二维矩阵编写一个高效的算法来搜索 m x n 矩阵 matrix 中的一个目标值 target 。该矩阵具有以下特性：
#每行的元素从左到右升序排列。每列的元素从上到下升序排列。
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # 1. 初始化搜索起点：左下角（行索引i = 最后一行，列索引j = 0）
        i, j = len(matrix) - 1, 0  # len(matrix)是行数，i从最后一行开始
        
        # 2. 循环搜索：只要i在有效行范围内（>=0），j在有效列范围内（<列数）
        while i >= 0 and j < len(matrix[0]):
            # 情况1：当前元素大于目标值 → 目标值不可能在当前行（因为行递增），向上移动一行
            if matrix[i][j] > target:
                i -= 1  # 行索引减1（上移）
            # 情况2：当前元素小于目标值 → 目标值不可能在当前列（因为列递增），向右移动一列
            elif matrix[i][j] < target:
                j += 1  # 列索引加1（右移）
            # 情况3：当前元素等于目标值 → 找到目标，返回True
            else:
                return True
        
        # 3. 循环结束仍未找到 → 返回False
        return False

#16 相交链表 给你两个单链表的头节点 headA 和 headB ，请你找出并返回两个单链表相交的起始节点。如果两个链表不存在相交节点，返回 null 。
class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode:
        # 初始化两个指针，分别指向两个链表的头节点
        A, B = headA, headB       
        # 当两个指针不相等时，继续遍历（相等时要么是交点，要么都是None）
        while A != B:
            # 指针A的移动规则：
            # 若A未到达链表A的末尾，则移到下一个节点；否则切换到链表B的头节点
            A = A.next if A else headB            
            # 指针B的移动规则：
            # 若B未到达链表B的末尾，则移到下一个节点；否则切换到链表A的头节点
            B = B.next if B else headA       
        # 当A == B时，返回该节点（可能是交点，也可能是None）
        return A

#16反转链表 给你单链表的头节点 head ，请你反转链表，并返回反转后的链表。
class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        # 初始化指针：
        # cur 指向当前要处理的节点（初始为头节点 head）
        # pre 指向当前节点的前一个节点（初始为 None，因为头节点反转后没有前节点）
        cur, pre = head, None
        
        # 遍历链表：当 cur 不为 None 时，继续处理
        while cur:
            # 步骤1：暂存 cur 的下一个节点（因为接下来要修改 cur.next）
            tmp = cur.next  # 例如原链表 1→2→3，cur=1 时，tmp=2
            
            # 步骤2：反转 cur 的 next 指针，让它指向 pre（前一个节点）
            cur.next = pre  # 例如 cur=1 时，1.next 从 2 改为 None（pre 初始为 None）
            
            # 步骤3：pre 移动到 cur 的位置（因为下一次循环中，当前 cur 会成为“前节点”）
            pre = cur       # 例如 pre 从 None 变为 1
            
            # 步骤4：cur 移动到下一个节点（用之前暂存的 tmp）
            cur = tmp       # 例如 cur 从 1 变为 2（继续处理下一个节点）
        
        # 遍历结束后，pre 指向原链表的尾节点（现在的头节点），返回 pre
        return pre

#17回文链表 给你一个单链表的头节点 head ，请你判断该链表是否为回文链表。如果是，返回 true ；否则，返回 false 。
class Solution:
    def isPalindrome(self, head: ListNode) -> bool:
        # 1. 初始化一个列表，用于存储链表的元素值
        vals = []       
        # 2. 遍历链表，将每个节点的值存入列表
        current_node = head  # 从链表的头节点开始遍历
        while current_node is not None:  # 当当前节点不为空时（未遍历完）
            vals.append(current_node.val)  # 将当前节点的值加入列表
            current_node = current_node.next  # 移动到下一个节点
        
        # 3. 判断列表是否为回文：原列表与反转列表是否相等
        # vals[::-1] 是 Python 中列表反转的语法（例如 [1,2,3]→[3,2,1]）
        return vals == vals[::-1]

#17环形链表 给你一个链表的头节点 head ，判断链表中是否有环。 如果链表中有某个节点，可以通过连续跟踪 next 指针再次到达，则链表中存在环。 
# 为了表示给定链表中的环，评测系统内部使用整数 pos 来表示链表尾连接到链表中的位置（索引从 0 开始）。注意：pos 不作为参数进行传递 。仅仅是为了标识链表的实际情况。
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head  # 乌龟和兔子同时从起点出发
        while fast and fast.next:
            slow = slow.next  # 乌龟走一步
            fast = fast.next.next  # 兔子走两步
            if fast is slow:  # 兔子追上乌龟（套圈），说明有环
                return True
        return False  # 访问到了链表末尾，无环

#18环形链表2 给定一个链表的头节点  head ，返回链表开始入环的第一个节点。 如果链表无环，则返回 null。
class Solution(object):
    def detectCycle(self, head):
        fast, slow = head, head
        while True:
            if not (fast and fast.next): return
            fast, slow = fast.next.next, slow.next
            if fast == slow: break
        fast = head
        while fast != slow:
            fast, slow = fast.next, slow.next
        return fast

#19 合并两个有序链表 将两个升序链表合并为一个新的 升序 链表并返回。新链表是通过拼接给定的两个链表的所有节点组成的。 
class Solution:
    def mergeTwoLists(self, l1: ListNode, l2: ListNode) -> ListNode:
        if not l1: return l2  # 终止条件，直到两个链表都空
        if not l2: return l1
        if l1.val <= l2.val:  # 递归调用
            l1.next = self.mergeTwoLists(l1.next,l2)
            return l1
        else:
            l2.next = self.mergeTwoLists(l1,l2.next)
            return l2

#20 两数相加 给你两个 非空 的链表，表示两个非负的整数。它们每位数字都是按照 逆序 的方式存储的，并且每个节点只能存储 一位 数字。
class Solution:
    # l1 和 l2 为当前遍历的节点（对应同一数位），carry 为上一位的进位
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode], carry=0) -> Optional[ListNode]:
        # 递归边界：当两个链表都遍历完（l1、l2 都为 None），且没有进位（carry=0），说明计算结束
        if l1 is None and l2 is None and carry == 0:
            return None
        
        # 计算当前位的总和：初始为上一位的进位，再累加 l1 和 l2 的当前位值
        s = carry
        if l1:  # 如果 l1 还有节点，累加其值，并移动到下一个节点（准备处理下一位）
            s += l1.val
            l1 = l1.next
        if l2:  # 如果 l2 还有节点，累加其值，并移动到下一个节点
            s += l2.val
            l2 = l2.next
        
        # 生成当前位的结果节点：
        # - 节点值为 s % 10（当前位的和对10取余，即当前位结果）
        # - 节点的 next 指向「下一位相加的结果」（递归处理下一位，新的进位是 s // 10）
        return ListNode(s % 10, self.addTwoNumbers(l1, l2, s // 10))

#21删除链表的倒数第 N 个结点 给你一个链表，删除链表的倒数第 n 个结点，并且返回链表的头结点。
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # 由于可能会删除链表头部，用哨兵节点简化代码
        left = right = dummy = ListNode(next=head)
        for _ in range(n):
            right = right.next  # 右指针先向右走 n 步
        while right.next:
            left = left.next
            right = right.next  # 左右指针一起走
        left.next = left.next.next  # 左指针的下一个节点就是倒数第 n 个节点
        return dummy.next

#22两两交换链表中的节点 给你一个链表，两两交换其中相邻的节点，并返回交换后链表的头节点。你必须在不修改节点内部的值的情况下完成本题（即，只能进行节点交换）。
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node0 = dummy = ListNode(next=head)  # 用哨兵节点简化代码逻辑
        node1 = head
        while node1 and node1.next:  # 至少有两个节点
            node2 = node1.next
            node3 = node2.next

            node0.next = node2  # 0 -> 2
            node2.next = node1  # 2 -> 1
            node1.next = node3  # 1 -> 3

            node0 = node1  # 下一轮交换，0 是 1
            node1 = node3  # 下一轮交换，1 是 3
        return dummy.next  # 返回新链表的头节点

#23随机链表的复制
class Solution:
    def copyRandomList(self, head: 'Node') -> 'Node':
        if not head: return
        dic = {}
        # 3. 复制各节点，并建立 “原节点 -> 新节点” 的 Map 映射
        cur = head
        while cur:
            dic[cur] = Node(cur.val)
            cur = cur.next
        cur = head
        # 4. 构建新节点的 next 和 random 指向
        while cur:
            dic[cur].next = dic.get(cur.next)
            dic[cur].random = dic.get(cur.random)
            cur = cur.next
        # 5. 返回新链表的头节点
        return dic[head]

#23 排序链表 给你链表的头结点 head ，请将其按 升序 排列并返回 排序后的链表 。
class Solution:
    def sortList(self, head: ListNode) -> ListNode:
        if not head or not head.next: return head # termination.
        # cut the LinkedList at the mid index.
        slow, fast = head, head.next
        while fast and fast.next:
            fast, slow = fast.next.next, slow.next
        mid, slow.next = slow.next, None # save and cut.
        # recursive for cutting.
        left, right = self.sortList(head), self.sortList(mid)
        # merge `left` and `right` linked list and return it.
        h = res = ListNode(0)
        while left and right:
            if left.val < right.val: h.next, left = left, left.next
            else: h.next, right = right, right.next
            h = h.next
        h.next = left if left else right
        return res.next





