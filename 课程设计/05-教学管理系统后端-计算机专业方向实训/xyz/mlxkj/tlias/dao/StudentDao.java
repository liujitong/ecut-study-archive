package xyz.mlxkj.tlias.dao;

import lombok.extern.slf4j.Slf4j;
import xyz.mlxkj.tlias.entity.Student;
import xyz.mlxkj.tlias.mapper.StudentMapper;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import org.springframework.stereotype.Repository;

/**
 * 学员表(student)数据DAO
 *
 * @author kancy
 * @since 2025-05-21 10:48:45
 * @description 由 Mybatisplus Code Generator 创建
 */
@Slf4j
@Repository
public class StudentDao extends ServiceImpl<StudentMapper, Student> {

}