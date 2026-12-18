from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker
DATABASE_URL="mysql+mysqldb://3hjQ55B6AhBbtib.root:ImjcxzXTE2njBTfF@gateway01.ap-northeast-1.prod.aws.tidbcloud.com:4000/sys?ssl_mode=VERIFY_IDENTITY&ssl_ca=<CA_PATH>"

engine =  create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={
        "ssl":{
            "ssl":True
        }
    }

)

SessionLocal=sessionmaker(bind=engine)
Base=declarative_base()