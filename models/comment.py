class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True)
    text = Column(String)
    user_id = Column(Integer)
    post_id = Column(Integer)