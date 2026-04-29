# ==================================================
# AI围坐 · 多Agent协同圆桌对话系统（完整版）
# 功能：多角色轮次发言、话题递进、简单记忆上下文
# ==================================================

import random
from datetime import datetime

# --------------------------
# 角色配置：每个Agent的人设、语气、思考方式
# --------------------------
class RoleAgent:
    def __init__(self, name, personality, speaking_style, perspective):
        self.name = name                # 角色名
        self.personality = personality  # 性格标签
        self.speaking_style = speaking_style  # 说话风格
        self.perspective = perspective  # 看问题的角度
        self.memory = []                # 对话记忆（简单上下文）

    def think(self, topic, history):
        """根据话题和历史对话，生成发言"""
        # 简单随机选择一个回应模板，模拟不同的思考逻辑
        templates = [
            f"【{self.name}·{self.personality}】从{self.perspective}来看，{topic}这件事{self.speaking_style}",
            f"【{self.name}】我注意到，{topic}的核心矛盾其实在于... {self.speaking_style}",
            f"【{self.name}·补充】结合刚才大家的说法，我想补充一点：{self.speaking_style}",
        ]
        response = random.choice(templates)
        self.memory.append((topic, response))
        return response

# --------------------------
# 初始化多Agent角色池
# --------------------------
def create_agents():
    return [
        RoleAgent(
            name="学霸",
            personality="理性严谨",
            speaking_style="应该从逻辑和数据层面拆解，而不是凭感觉下结论。",
            perspective="科学与理性"
        ),
        RoleAgent(
            name="杠精",
            personality="批判性强",
            speaking_style="我不认同这个观点，它存在明显的逻辑漏洞和片面性。",
            perspective="反向与质疑"
        ),
        RoleAgent(
            name="理性者",
            personality="中立客观",
            speaking_style="客观来看，这件事利弊共存，需要辩证看待。",
            perspective="平衡与折中"
        ),
        RoleAgent(
            name="文艺青年",
            personality="感性浪漫",
            speaking_style="这件事带着氛围感去感受，比理性分析更有温度。",
            perspective="情感与体验"
        ),
        RoleAgent(
            name="实干家",
            personality="务实落地",
            speaking_style="别空谈理论，关键是怎么把想法变成实际行动。",
            perspective="执行与落地"
        )
    ]

# --------------------------
# 圆桌会议核心逻辑
# --------------------------
def roundtable_discussion(topic, rounds=3):
    """
    模拟多轮圆桌讨论
    :param topic: 讨论主题
    :param rounds: 讨论轮数
    """
    agents = create_agents()
    history = []

    print("=" * 60)
    print(f"【AI围坐 · 多Agent圆桌会议】")
    print(f"时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"主题：{topic}")
    print(f"参与角色：{[agent.name for agent in agents]}")
    print("=" * 60)

    for round_num in range(1, rounds + 1):
        print(f"\n--- 第 {round_num} 轮讨论 ---")
        # 随机打乱发言顺序，模拟真实圆桌的随机性
        random.shuffle(agents)
        for agent in agents:
            speech = agent.think(topic, history)
            print(speech)
            history.append((agent.name, speech))

    print("\n" + "=" * 60)
    print("【讨论结束】已保存所有Agent的发言记录")
    print("=" * 60)

    # 简单输出每个Agent的记忆（上下文）
    print("\n--- 角色发言记忆汇总 ---")
    for agent in agents:
        print(f"{agent.name} 发言次数：{len(agent.memory)}")

# --------------------------
# 主程序入口
# --------------------------
if __name__ == "__main__":
    # 可以直接在这里修改主题和轮数
    main_topic = "人工智能未来发展对普通人的影响"
    discussion_rounds = 3

    roundtable_discussion(main_topic, rounds=discussion_rounds)

