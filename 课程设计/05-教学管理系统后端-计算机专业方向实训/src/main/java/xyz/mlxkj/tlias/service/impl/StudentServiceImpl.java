package xyz.mlxkj.tlias.service.impl;

import com.github.pagehelper.Page;
import com.github.pagehelper.PageHelper;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import xyz.mlxkj.tlias.mapper.StudentMapper;
import xyz.mlxkj.tlias.pojo.Clazz;
import xyz.mlxkj.tlias.pojo.PageResult;
import xyz.mlxkj.tlias.pojo.Student;
import xyz.mlxkj.tlias.pojo.StudentQueryParam;
import xyz.mlxkj.tlias.service.StudentService;

import java.time.LocalDateTime;
import java.util.List;

@Slf4j
@Service
public class StudentServiceImpl implements StudentService {
    @Autowired
    private StudentMapper studentMapper;
    @Override
    public PageResult page(StudentQueryParam studentQueryParam) {
//使用插件 分页插件 分页的事情交给插件  条件查询的事情 自己来做
        //1:通过分页插件设置分页参数
        PageHelper.startPage(studentQueryParam.getPage(), studentQueryParam.getPageSize());//将分页的事情交给插件
        //2:我们来完成条件查询
        List<xyz.mlxkj.tlias.pojo.Student> studentList = studentMapper.list(studentQueryParam);
        //3:获取分页结果 --将查询结果转换成一个 封装总条数 当前列表的对象 Page--底层是一个List集合
        Page<xyz.mlxkj.tlias.pojo.Student> page = (Page<xyz.mlxkj.tlias.pojo.Student>) studentList;
        //4:将查询结果转换成一个对象  PageResult
        return new PageResult(page.getTotal(), page.getResult());
    }

    @Override
    public void save(Student student) {
//        补全基础属性
        student.setCreateTime(LocalDateTime.now());
        student.setUpdateTime(LocalDateTime.now());
        studentMapper.insert(student);
    }

    @Override
    public Student getById(Integer id) {
        log.info("根据id查询学生：{}", id);
        Student student =  studentMapper.getById(id);
        if (student == null) {
            return null;
        }
        return student;

    }

    @Override
    public void update(Student student) {
        log.info("修改学生信息：{}", student);
        student.setUpdateTime(LocalDateTime.now());
        //更新学生信息
        studentMapper.update(student);
    }

    @Override
    public void delete(Integer id) {
        log.info("删除学生信息：{}", id);
        //删除学生信息
        studentMapper.delete(id);
    }

    @Override
    public void updateViolation(Integer id, Integer score) {
//        查询学生，将学生违纪次数+1，违纪分数+score;
        Student student = studentMapper.getById(id);
        if (student == null) {
            return;
        }
        student.setViolationCount(student.getViolationCount() + 1);
        student.setViolationScore(student.getViolationScore() + score);
        studentMapper.update(student);
    }
}
