import psycopg2
from psycopg2 import sql

# Function to create a connection to the database
def create_connection():
    try:
        conn = psycopg2.connect(
            dbname="HWIC",       # Replace with your DB name
            user="postgres",         # Replace with your DB user
            password="oracledatabase", # Replace with your DB password
            host="localhost",            # Database host (localhost or IP)
            port="5432"                  # Default PostgreSQL port
        )
        return conn
    except Exception as e:
        print(f"Error: Unable to connect to the database - {e}")
        return None

# Function to create all tables with improved relations
def create_all_tables():
    conn = create_connection()
    if conn is None:
        return False
    
    try:
        cursor = conn.cursor()

        # Create Student table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS student (
            student_id SERIAL PRIMARY KEY,
            registration_no INT NOT NULL,
            name VARCHAR(100) NOT NULL,
            date_of_birth DATE,
            gender VARCHAR(10),
            address VARCHAR(255),
            email VARCHAR(100),
            phone_number VARCHAR(20),
            enrollment_date DATE,
            major VARCHAR(50),
            gpa DECIMAL(3, 2),
            year_of_study INT,
            blood_group VARCHAR(7),
            ethnicity VARCHAR(25),
            religion VARCHAR(25),
            disablity VARCHAR(3),
          
            status VARCHAR(50)
        );
        """
        cursor.execute(create_table_query)
        conn.commit()

        # Create Professor table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS professor (
            professor_id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            department_id INT REFERENCES department(department_id),
            email VARCHAR(100),
            phone_number VARCHAR(20),
            office_location VARCHAR(100),
            hire_date DATE,
            salary DECIMAL(10, 2),
            courses_taught VARCHAR(255),
            degree VARCHAR(50),
            research_interests TEXT
        );
        """
        cursor.execute(create_table_query)
        conn.commit()

        # Create Course table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS course (
            course_id SERIAL PRIMARY KEY,
            course_name VARCHAR(100) NOT NULL,
            course_code VARCHAR(50),
            description TEXT,
            department_id INT REFERENCES department(department_id),
            credit_hours INT,
            semester_offered VARCHAR(20),
            schedule VARCHAR(50),
            professor_id INT REFERENCES professor(faculty_id),
            prerequisites VARCHAR(255)
        );
        """
        cursor.execute(create_table_query)
        conn.commit()

        # Create Department table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS department (
            department_id SERIAL PRIMARY KEY,
            department_name VARCHAR(100) NOT NULL,
            department_head VARCHAR(100),
            office_location VARCHAR(100),
            budget DECIMAL(15, 2),
            contact_info VARCHAR(100)
        );
        """
        cursor.execute(create_table_query)
        conn.commit()

        # Create Classroom table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS classroom (
            classroom_id SERIAL PRIMARY KEY,
            room_number VARCHAR(50),
            building_name VARCHAR(100),
            seating_capacity INT,
            equipment TEXT,
            assigned_courses VARCHAR(255)
        );
        """
        cursor.execute(create_table_query)
        conn.commit()

        # Create Administrator table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS administrator (
            admin_id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            position VARCHAR(50),
            email VARCHAR(100),
            phone_number VARCHAR(20),
            office_location VARCHAR(100),
            salary DECIMAL(10, 2)
        );
        """
        cursor.execute(create_table_query)
        conn.commit()

        # Create Course Enrollment table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS course_enrollment (
            enrollment_id SERIAL PRIMARY KEY,
            student_id INT REFERENCES student(student_id),
            course_id INT REFERENCES course(course_id),
            enrollment_date DATE,
            grade VARCHAR(5),
            status VARCHAR(50)
        );
        """
        cursor.execute(create_table_query)
        conn.commit()

        # Create Exam table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS exam (
            exam_id SERIAL PRIMARY KEY,
            exam_name VARCHAR(100),
            course_id INT REFERENCES course(course_id),
            exam_date DATE,
            duration INTERVAL,
            location VARCHAR(100),
            maximum_marks INT,
            instructor VARCHAR(100)
        );
        """
        cursor.execute(create_table_query)
        conn.commit()

        # Create Library table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS library (
            library_id SERIAL PRIMARY KEY,
            library_name VARCHAR(100),
            location VARCHAR(100),
            number_of_books INT,
            collection_type VARCHAR(50),
            library_staff VARCHAR(255)
        );
        """
        cursor.execute(create_table_query)
        conn.commit()

        # Create Event table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS event (
            event_id SERIAL PRIMARY KEY,
            event_name VARCHAR(100),
            event_date DATE,
            event_type VARCHAR(50),
            location VARCHAR(100),
            organizing_department VARCHAR(100),
            participants VARCHAR(255)
        );
        """
        cursor.execute(create_table_query)
        conn.commit()

        # Create Event Participation table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS event_participation (
            event_id INT REFERENCES event(event_id),
            student_id INT REFERENCES student(student_id),
            participation_date DATE,
            PRIMARY KEY (event_id, student_id)
        );
        """
        cursor.execute(create_table_query)
        conn.commit()

    except Exception as e:
        print(f"Error creating tables: {e}")
    finally:
        cursor.close()
        conn.close()
