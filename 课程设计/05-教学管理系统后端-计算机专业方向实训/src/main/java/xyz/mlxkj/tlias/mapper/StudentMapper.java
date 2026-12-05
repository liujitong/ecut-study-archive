package xyz.mlxkj.tlias.mapper;

import org.apache.ibatis.annotations.Delete;
import org.apache.ibatis.annotations.Insert;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Select;
import xyz.mlxkj.tlias.pojo.Student;
import xyz.mlxkj.tlias.pojo.StudentQueryParam;

import java.util.List;
import java.util.Map;

@Mapper
public interface StudentMapper {

    @Select("SELECT COUNT(*) FROM student WHERE clazz_id = #{id}")
    int countByClazzId(Integer id);


    List<Student> list(StudentQueryParam studentQueryParam);

@Insert("INSERT INTO student (name, no, gender, phone, id_card, is_college, address, degree, graduation_date, clazz_id, create_time, update_time) " +
        "VALUES (#{name}, #{no}, #{gender}, #{phone}, #{idCard}, #{isCollege}, #{address}, #{degree}, #{graduationDate}, #{clazzId}, #{createTime}, #{updateTime})")
    void insert(Student student);

    @Select("SELECT * FROM student WHERE id = #{id}")
    Student getById(Integer id);


    void update(Student student);

    @Delete("DELETE FROM student WHERE id = #{id}")
    void delete(Integer id);

    List<Map> countStudentDegreeData();



    List<Map<String, Object>> countStudentClassData();
}
