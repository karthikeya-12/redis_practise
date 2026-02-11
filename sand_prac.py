import asyncio
import random

from langchain_sandbox import PyodideSandbox

tool = PyodideSandbox(
    allow_net=True, sessions_dir=r"D:\Projects\pytests\version1\practise\logs"
)

path = "C://Users//vemak//.cache//kagglehub//datasets//hassanjameelahmed//olympic-dataset//versions//1//CountriesSD.csv"


async def run(codes: str | None = None):
    code = """
        from datetime import datetime
        print(datetime.now())
        """
    if not codes:
        codes = code
    result = await tool.execute(code=codes)
    return result


if __name__ == "__main__":
    codes = """
    import micropip
    import asyncio
    async def install():
        await micropip.install("numpy")
    asyncio.run(install())
    import numpy as np
    arr = np.array([
    [1,2,3,4],
    [2,3,4,5],
    [3,4,5,6]
    ])
    print(arr)
    """
    codes = [codes, None]
    res = asyncio.run(run(codes=codes[random.randint(0, 1)]))
    print(res.__dict__)
    print(res.stdout)
    print(res.execution_time)
