from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # CORSS ORIGIN RESOURCE SHARING

app=FastAPI(
    title="Story AI",
    description="Story AI is a tool that helps you generate stories",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],# get post pull
    allow_headers=["*"],# addtional info to send 


)

if __name__=="__main__":
    import uvicorn
    uvicorn.run("main:app",host="0.0.0.0",port=8000,reload=True)