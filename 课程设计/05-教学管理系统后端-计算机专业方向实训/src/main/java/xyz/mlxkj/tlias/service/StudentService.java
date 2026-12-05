package xyz.mlxkj.tlias.service;

import org.springframework.stereotype.Service;
import xyz.mlxkj.tlias.pojo.PageResult;
import xyz.mlxkj.tlias.pojo.Student;
import xyz.mlxkj.tlias.pojo.StudentQueryParam;

@Service
public interface StudentService {
    PageResult page(StudentQueryParam studentQueryParam);

    void save(Student student);

    Student getById(Integer id);

    void update(Student student);

    void delete(Integer id);

    void updateViolation(Integer id, Integer score);
}
