#!/usr/bin/env python3
"""
星港遗迹：命令行自选冒险游戏 (Choose Your Own Adventure)
使用 GitHub Copilot 辅助构建，仅依赖 Python 标准库，直接运行：python adventure.py
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass(frozen=True)
class Choice:
    """单个选项的数据结构：描述文本、目标场景 ID、以及可选的前置道具条件。"""

    label: str
    next_scene: str
    required_item: Optional[str] = None


@dataclass(frozen=True)
class Scene:
    """单个场景节点的数据结构：标题、剧情文本、选项列表、获得道具与结局标记。"""

    title: str
    description: str
    choices: List[Choice] = field(default_factory=list)
    grant_item: Optional[str] = None
    ending: Optional[str] = None  # "win" 表示胜利结局，"lose" 表示失败结局


# 完整剧情图：共 17 个场景节点，包含多条分支、道具条件与 5 个不同结局（2 胜 3 负）
SCENES: Dict[str, Scene] = {
    "start": Scene(
        title="序章：废弃星港的紧急信号",
        description=(
            "凌晨三点，你的小型勘探船迫降在荒废已久的「天穹七号」轨道星港外围。\n"
            "仪表盘显示主电源仅剩 15%，但星港深处却传来微弱的求救信标。\n"
            "你站在气闸舱门前，面前有三条路：左侧是闪烁着应急红灯的维修走廊，"
            "右侧是布满霜冻的货运电梯井，正前方则是半掩的中央控制大厅。"
        ),
        choices=[
            Choice("走左侧维修走廊，先寻找备用电池", "maintenance_corridor"),
            Choice("进入正前方中央控制大厅，直连主机", "control_hall"),
            Choice("沿右侧货运电梯井向下攀爬，避开主通道", "cargo_shaft"),
        ],
    ),
    "maintenance_corridor": Scene(
        title="场景 1：维修走廊",
        description=(
            "维修走廊里弥漫着冷却液的味道。你在墙角的工具箱里翻到了一枚「应急脉冲电池」，\n"
            "同时听见前方配电室传来机械巡逻犬的金属脚步声。"
        ),
        grant_item="应急脉冲电池",
        choices=[
            Choice("悄悄潜入配电室，尝试恢复局部供电", "power_room"),
            Choice("退回气闸大厅，改道前往中央控制大厅", "control_hall"),
        ],
    ),
    "power_room": Scene(
        title="场景 2：配电室的抉择",
        description=(
            "配电室的备用发电机处于休眠状态，旁边有一台贴着封条的旧终端。\n"
            "如果你强行拉闸供电，可能会惊动巡逻犬；但先破解终端或许能关闭安保。"
        ),
        choices=[
            Choice("直接插入应急脉冲电池并拉闸启动", "power_surge", required_item="应急脉冲电池"),
            Choice("先尝试破解旧终端上的安保日志", "terminal_hack"),
            Choice("放弃启动，从通风管道爬向实验室", "vent_duct"),
        ],
    ),
    "power_surge": Scene(
        title="结局 A：过载警报（失败）",
        description=(
            "你强行接通高压总线，整条走廊的探照灯瞬间亮起——巡逻犬集群立刻锁定了你的位置。\n"
            "在能量护盾耗尽前，你没能冲出气闸舱。冒险到此结束。"
        ),
        ending="lose",
    ),
    "terminal_hack": Scene(
        title="场景 3：旧终端的秘密",
        description=(
            "你在终端日志里发现星港当年的撤离口令，并成功将安保系统切换为「维护白名单」模式。\n"
            "同时，屏幕上弹出一条隐藏记录：一张「主控密钥卡」被遗落在了观测塔。"
        ),
        grant_item="维护白名单权限",
        choices=[
            Choice("前往观测塔寻找主控密钥卡", "observation_tower"),
            Choice("直接前往中央控制大厅启动信标", "control_hall"),
        ],
    ),
    "vent_duct": Scene(
        title="场景 4：狭窄通风管道",
        description=(
            "通风管道里积满尘埃，你在拐角处捡到一卷「绝缘胶带」，\n"
            "前方出口分别通往生物实验室和中央控制大厅。"
        ),
        grant_item="绝缘胶带",
        choices=[
            Choice("爬进生物实验室一探究竟", "bio_lab"),
            Choice("从上方格栅落入中央控制大厅", "control_hall"),
        ],
    ),
    "cargo_shaft": Scene(
        title="场景 5：货运电梯井",
        description=(
            "你顺着结霜的维修梯向下攀爬，却发现下方三层完全淹没在失重泄漏的低温液氮雾气中。\n"
            "继续往下没有防护服极其危险，但侧面有一扇虚掩的货舱门。"
        ),
        choices=[
            Choice("推开侧面货舱门，进入补给区", "supply_bay"),
            Choice("咬牙继续向下攀爬到底层", "cryo_accident"),
        ],
    ),
    "cryo_accident": Scene(
        title="结局 B：低温失温（失败）",
        description=(
            "液氮雾气迅速冻结了你的宇航服关节，通信频道在零下 180 度的寂静中彻底中断。\n"
            "你的探险止步于电梯井底。"
        ),
        ending="lose",
    ),
    "supply_bay": Scene(
        title="场景 6：星港补给区",
        description=(
            "补给区保存完好。你在一台无人值守的医疗柜中找到了「高能氧气罐」，\n"
            "还发现了一条直通观测塔的检修阶梯。"
        ),
        grant_item="高能氧气罐",
        choices=[
            Choice("沿检修阶梯登上观测塔", "observation_tower"),
            Choice("穿过货舱连廊前往生物实验室", "bio_lab"),
        ],
    ),
    "bio_lab": Scene(
        title="场景 7：静滞生物实验室",
        description=(
            "实验室中央的培养舱早已断电，但实验台上留有一本加密笔记和一把「紧急破窗锤」。\n"
            "笔记最后一页写着：『求救信标并非人类发出，而是星港 AI 在等待重启。』"
        ),
        grant_item="紧急破窗锤",
        choices=[
            Choice("带着线索前往中央控制大厅核实真相", "control_hall"),
            Choice("登上观测塔寻找更高权限的密钥", "observation_tower"),
        ],
    ),
    "observation_tower": Scene(
        title="场景 8：星港观测塔",
        description=(
            "透过全景穹顶，你能看见远方星云缓缓旋转。在控制台的锁闭玻璃盒里，\n"
            "静静躺着一枚闪烁蓝光的「主控密钥卡」。"
        ),
        choices=[
            Choice("使用维护白名单权限优雅解锁玻璃盒", "tower_unlocked", required_item="维护白名单权限"),
            Choice("用紧急破窗锤直接砸开玻璃盒", "tower_unlocked", required_item="紧急破窗锤"),
            Choice("徒手尝试撬开锁扣", "tower_alarm"),
        ],
    ),
    "tower_alarm": Scene(
        title="结局 C：防盗封锁（失败）",
        description=(
            "暴力撬锁触发了观测塔的物理隔离程序，厚重的防爆门瞬间落下，\n"
            "将你困在了没有外援的穹顶之内。"
        ),
        ending="lose",
    ),
    "tower_unlocked": Scene(
        title="场景 9：取得主控密钥卡",
        description=(
            "你顺利拿到了「主控密钥卡」。此时通讯器响起星港 AI「艾琳」的合成语音：\n"
            "『检测到合法密钥，请前往中央控制大厅完成最终指令。』"
        ),
        grant_item="主控密钥卡",
        choices=[
            Choice("立即赶往中央控制大厅", "control_hall"),
        ],
    ),
    "control_hall": Scene(
        title="终章：中央控制大厅",
        description=(
            "巨大的全息星图悬停在控制大厅中央。主控台前有两个插槽：\n"
            "一个是重启星港导航灯塔的「救援与导航接口」，另一个是彻底格式化并自毁的「数据销毁开关」。"
        ),
        choices=[
            Choice("插入主控密钥卡，重启星港导航灯塔并发送星际救援坐标", "ending_true_win", required_item="主控密钥卡"),
            Choice("使用应急脉冲电池强行激活近程求救信标", "ending_escape_win", required_item="应急脉冲电池"),
            Choice("在没有密钥的情况下盲目按下应急重启键", "ending_lockout"),
        ],
    ),
    "ending_true_win": Scene(
        title="结局 D：星港重燃（完美胜利）",
        description=(
            "主控密钥卡验证通过！天穹七号的主反应堆平稳重启，璀璨的导航灯塔光束刺破黑暗星域。\n"
            "星港 AI「艾琳」向你致谢，并将整座星港的完整星图数据同步至你的勘探船。\n"
            "不到半小时后，联盟救援舰队循光而来。你不仅安全脱险，还成为了星港新任守护者！"
        ),
        ending="win",
    ),
    "ending_escape_win": Scene(
        title="结局 E：险境生还（普通胜利）",
        description=(
            "应急脉冲电池勉强点亮了近程信标三分钟，足够一艘路过的商船捕捉到你的坐标。\n"
            "虽然星港主体依然沉睡，但你成功带着第一手勘探记录平安返航。"
        ),
        ending="win",
    ),
    "ending_lockout": Scene(
        title="结局 F：系统永久锁死（失败）",
        description=(
            "未授权的重启指令触发了保护性熔断，控制大厅陷入彻底黑暗。\n"
            "你的探测船电量也随之耗尽，只能等待未知的漂流。"
        ),
        ending="lose",
    ),
}


def format_inventory(inventory: List[str]) -> str:
    """格式化背包道具显示文本。"""
    return "、".join(inventory) if inventory else "（空）"


def choose_option(valid_choices: List[Choice]) -> Choice:
    """循环读取用户输入，直到获得合法选项编号。"""
    while True:
        raw = input("\n请输入选项编号（或输入 q 退出）：").strip().lower()
        if raw == "q":
            raise SystemExit(0)
        if raw.isdigit():
            idx = int(raw) - 1
            if 0 <= idx < len(valid_choices):
                return valid_choices[idx]
        print("输入无效，请输入列表中的数字编号。")


def play_once() -> None:
    """运行一局完整的文字冒险。"""
    current_id = "start"
    inventory: List[str] = []

    print("=" * 56)
    print("        星港遗迹：Choose Your Own Adventure")
    print("=" * 56)

    while True:
        scene = SCENES[current_id]

        # 若当前场景赠送道具且背包尚未拥有，则加入背包
        if scene.grant_item and scene.grant_item not in inventory:
            inventory.append(scene.grant_item)
            newly_got = f"  [获得道具：{scene.grant_item}]"
        else:
            newly_got = ""

        print(f"\n【{scene.title}】{newly_got}")
        print(scene.description)
        print(f"当前背包：{format_inventory(inventory)}")

        # 若到达结局节点，输出胜负提示并结束本局
        if scene.ending is not None:
            tag = "🎉 恭喜通关！" if scene.ending == "win" else "💀 冒险失败"
            print(f"\n>>> {tag} <<<")
            return

        # 过滤当前满足道具条件的可用选项
        available = [
            c for c in scene.choices
            if c.required_item is None or c.required_item in inventory
        ]
        if not available:
            print("\n你没有任何满足条件的行动选项，陷入了绝境。")
            return

        print("\n你可以选择：")
        for i, choice in enumerate(available, start=1):
            req_note = f"（需：{choice.required_item}）" if choice.required_item else ""
            print(f"  {i}. {choice.label}{req_note}")

        picked = choose_option(available)
        current_id = picked.next_scene


def main() -> None:
    """游戏主循环，支持通关或失败后重玩。"""
    while True:
        play_once()
        again = input("\n是否重新开始一局？(y/n)：").strip().lower()
        if again != "y":
            print("感谢游玩《星港遗迹》，再见！")
            break


if __name__ == "__main__":
    main()
