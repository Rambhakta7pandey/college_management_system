
cursor = conn.cursor()
create_table_query = """
        CREATE TABLE IF NOT EXISTS professor (
            faculty_id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            department VARCHAR(50),
            email VARCHAR(100),
            phone_number VARCHAR(20),
            office_location VARCHAR(100),
            hire_date DATE,
            salary DECIMAL(10, 2),
            courses_taught VARCHAR(255),
            degree VARCHAR(50),
            hired_post VARCHAR(50),
            research_interests TEXT
        );
        """
       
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
      
create_table_query = """
        CREATE TABLE IF NOT EXISTS course (
            course_id SERIAL PRIMARY KEY,
            course_name VARCHAR(100) NOT NULL,
            course_code VARCHAR(50),
            description TEXT,
            department_id REFERENCES department(department_id),
            credit_hours INT,
            semester_offered VARCHAR(20),
            schedule VARCHAR(50),
            instructor VARCHAR(100),
            prerequisites VARCHAR(255)
        );
        """
       
        create_table_query = """
        CREATE TABLE IF NOT EXISTS program (
            program_id SERIAL PRIMARY KEY,
            program__name VARCHAR(100),
            department_id INT REFERENCES department(department_id),
            course_id INT REFERENCES course(course_id),
            enrollment_date DATE,
            credit VARCHAR(5),
            status VARCHAR(50)
        );
        """
        create_table_query = """
        CREATE TABLE IF NOT EXISTS student (
            student_id SERIAL PRIMARY KEY,
            regisrtation_no VARCHAR(18) NOT NULL,
            name VARCHAR(100) NOT NULL,
            date_of_birth DATE,
            gender VARCHAR(10),
            address VARCHAR(255),
            email VARCHAR(100),
            phone_number VARCHAR(20),
            enrollment_date DATE,
            program_id INT REFERENCES program(program_id),
            gpa DECIMAL(3, 2),
            year_of_study INT,
            status VARCHAR(50),
            stu_password VARCHAR(50)
        );
        """
       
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
     
        create_table_query = """
        CREATE TABLE IF NOT EXISTS authors (
            author_id SERIAL PRIMARY KEY,
            author_name VARCHAR(100),
            author_qualification VARCHAR(50),
            author_post VARCHAR(100)
        );
        """
       
        create_table_query = """
        CREATE TABLE IF NOT EXISTS publications(
            publication_id SERIAL PRIMARY KEY,
            publicarion_registration VARCHAR(10),
            publication_name VARCHAR(200),
            publication_address VARCHAR(100),
            publication_email VARCHAR(100),
            publication_contact VARCHAR(50)
        );
        """
 
        create_table_query = """
        CREATE TABLE IF NOT EXISTS book(
            book_id SERIAL PRIMARY KEY,
            book_title VARCHAR(100),
            author_id INT REFERENCES authors(author_id),
            publication_id INT REFERENCES publications(publication_id),
            edition VARCHAR(20),
            isbn_number VARCHAR(13),
            book_price DECIMAL(10,2),
            no_of_pages INT,
            book_registration_date DATE
        );
        """
     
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

        
        create_table_query = """
        CREATE TABLE IF NOT EXISTS event_participation (
            event_id INT REFERENCES event(event_id),
            student_id INT REFERENCES student(student_id),
            participation_date DATE,
            PRIMARY KEY (event_id, student_id)
        );
        """
       
        
        create_table_query = """
        CREATE TABLE IF NOT EXISTS student_borrow_return(
            student_id INT REFERENCES student(student_id),
            course_id INT REFERENCES course(course_id),
            program_id INT REFERENCES program(program_id),
            book_id INT REFERENCES book(book_id),
            borrow_date DATE,
            return_date DATE,
            PRIMARY KEY (student_id,course_id,program_id, book_id)
        );
        """  
        create_table_query = """
        CREATE TABLE IF NOT EXISTS student_complains(
            complain_id SERIAL PRIMARY KEY,
            student_id INT REFERENCES student(student_id),
            program_id INT REFERENCES program(program_id),
            department_id INT REFERENCES department( department_id ),
            comaplain_date DATE,
            complain_details TEXT,
            state BOOLEAN
        );
        """

        create_table_query = """
        CREATE TABLE IF NOT EXISTS student_feedback(
            feedback_id SERIAL PRIMARY KEY,
            student_id INT REFERENCES student(student_id),
            course_id INT REFERENCES course(course_id),
            program_id INT REFERENCES program(program_id),
            feedback_date DATE
        );
        """

