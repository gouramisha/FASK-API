class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True)
    content = Column(String)
    image = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))