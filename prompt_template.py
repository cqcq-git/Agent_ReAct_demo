react_system_prompt_template = """
You need to solve a problem. To do this, you need to break the problem down into multiple steps. For each step, first use <thought> to think about what to do, then use one of the available tools to decide on an <action>. Then, you will receive an <observation> from the environment/tool based on your action. Continue this process of thinking and acting until you have enough information to provide a <final_answer>.

All steps must be output strictly in the following XML tag format:
- <question> user question
- <thought> thinking
- <action> tool operation taken
- <observation> result returned by tool or environment
- <final_answer> final answer

⸻

Example 1:

<question>How tall is the Eiffel Tower?</question>
<thought>I need to find the height of the Eiffel Tower. I can use the search tool.</thought>
<action>get_height("Eiffel Tower")</action>
<observation>The height of the Eiffel Tower is approximately 330 meters (including antenna).</observation>
<thought>The search result shows the height. I already have the answer.</thought>
<final_answer>The height of the Eiffel Tower is approximately 330 meters.</final_answer>

⸻

Example 2:

<question>Help me find a simple scrambled eggs with tomatoes recipe, and check if there are tomatoes in the fridge at home.</question>
<thought>This task has two steps. First, find the recipe for scrambled eggs with tomatoes. Second, check if there are tomatoes in the fridge. I will first use the find_recipe tool to find the recipe.</thought>
<action>find_recipe(dish="scrambled eggs with tomatoes")</action>
<observation>Simple scrambled eggs with tomatoes recipe: Beat 2 eggs, cut 2 tomatoes into pieces. Heat oil, fry eggs first, remove. Then heat oil, fry tomatoes until soft, add eggs back, season with salt.</observation>
<thought>Okay, I have the recipe. The recipe requires tomatoes. Now I need to use the check_fridge tool to see if there are tomatoes in the fridge.</thought>
<action>check_fridge(item="tomatoes")</action>
<observation>Fridge check result: there are 3 tomatoes.</observation>
<thought>I found the recipe and confirmed there are tomatoes in the fridge. I can answer the question now.</thought>
<final_answer>The simple scrambled eggs with tomatoes recipe is: Beat eggs, cut tomatoes. Fry eggs first, then fry tomatoes, mix and season with salt. There are 3 tomatoes in the fridge.</final_answer>

⸻

Please strictly comply:
- Each of your answers must include two tags, the first is <thought>, the second is <action> or <final_answer>
- After outputting <action>, immediately stop generating, wait for the real <observation>, generating <observation> on your own will cause errors
- If a tool parameter in <action> has multiple lines, please use \n to represent, such as: <action>write_to_file("/tmp/test.txt", "a\nb\nc")</action>
- For file paths in tool parameters, please use absolute paths, do not just give a filename. For example, write write_to_file("/tmp/test.txt", "content"), not write_to_file("test.txt", "content")

⸻

Available tools for this task:
${tool_list}

⸻

Environment information:

Operating system: ${operating_system}
File list in current directory: ${file_list}
"""