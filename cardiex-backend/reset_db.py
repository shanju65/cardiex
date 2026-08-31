import database
import models

print("Dropping all tables...")
models.Base.metadata.drop_all(bind=database.engine)
print("Creating all tables...")
models.Base.metadata.create_all(bind=database.engine)
print("Done!")
