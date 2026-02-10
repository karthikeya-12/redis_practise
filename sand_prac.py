import asyncio

from langchain_sandbox import PyodideSandbox

tool = PyodideSandbox(
    allow_net=True, sessions_dir=r"D:\Projects\pytests\version1\practise\logs"
)

path = "C://Users//vemak//.cache//kagglehub//datasets//hassanjameelahmed//olympic-dataset//versions//1//CountriesSD.csv"


async def run():
    code = """
        from datetime import datetime
        print(datetime.now())
        """

    result = await tool.execute(code=code.format(path=path))
    return result


if __name__ == "__main__":
    res = asyncio.run(run())
    print(res.__dict__)
    print(res.stdout)
    print(res.execution_time)
