from report_generator import ReportGenerator


def main():
    print("🤖 欢迎使用智能日报生成器！")
    print("请输入你今天的工作要点，每行一条，输入空行结束：")

    # 收集用户输入
    user_inputs = []
    while True:
        line = input()
        if not line.strip():
            break
        user_inputs.append(line)

    if not user_inputs:
        print("没有输入内容，已退出。")
        return

    # 将输入列表合并成一个字符串
    input_text = "\n".join(user_inputs)

    # 生成日报
    print("\n正在生成日报，请稍候...\n")
    generator = ReportGenerator()
    report = generator.generate(input_text)

    # 输出结果
    print("✨ 日报生成完毕：\n")
    print(report)

    # 保存到文件d
    with open("daily_report.md", "w", encoding="utf-8") as f:
        f.write(report)
    print("\n✅ 日报已自动保存到当前目录下的 'daily_report.md' 文件中。")


if __name__ == "__main__":
    main()