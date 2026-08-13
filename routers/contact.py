from fastapi import APIRouter

router = APIRouter()

@router.get("/contacts") # 一覧表示
async def get_contact_all():
    pass

@router.post("/contacts") # 新規作成
async def create_contact():
    pass

@router.get("/contacts/{contact_id}") # 詳細表示
async def get_contact():
    pass

@router.put("/contacts/{contact_id}") # 更新
async def update_contact():
    pass

@router.delete("/contacts/{contact_id}") # 削除
async def delete_contact():
    pass
