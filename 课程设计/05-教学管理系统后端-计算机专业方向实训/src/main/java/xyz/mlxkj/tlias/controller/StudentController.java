package xyz.mlxkj.tlias.controller;

import lombok.extern.slf4j.Slf4j;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import xyz.mlxkj.tlias.pojo.PageResult;
import xyz.mlxkj.tlias.pojo.Result;
import xyz.mlxkj.tlias.pojo.Student;
import xyz.mlxkj.tlias.pojo.StudentQueryParam;
import xyz.mlxkj.tlias.service.StudentService;

import java.util.List;

@RestController
@RequestMapping("/students")
public class StudentController {
    private static final Logger log = LoggerFactory.getLogger(StudentController.class);

    @Autowired
    private StudentService studentService;

    /**
     * 分页查询
     * @param studentQueryParam
     * @return
     */
    @GetMapping
    public Result page(StudentQueryParam studentQueryParam)
    {
        log.info("查询所有学生信息 {}", studentQueryParam);
        PageResult pageResult = studentService.page(studentQueryParam);
        log.info("查询所有学生信息完成 结果{}",pageResult);
        return Result.success(pageResult);
    }

    /**
     * 添加学生
     * @param student
     * @return
     */
    @PostMapping
    public Result save(@RequestBody Student student)
    {
        log.info("保存学生信息 {}", student);
        studentService.save(student);
        log.info("保存学生信息完成 结果{}",student);
        return Result.success();
    }
    @GetMapping("/{id}")
    public Result getById(@PathVariable Integer id)
    {
        log.info("根据id查询学生信息 {}", id);
        Student student = studentService.getById(id);
        log.info("根据id查询学生信息完成 结果{}",student);
        return Result.success(student);
    }

    /**
     * 修改学生信息
     * @param student
     * @return
     */
    @PutMapping
    public Result update(@RequestBody Student student)
    {
        log.info("修改学生信息 {}", student);
        studentService.update(student);
        log.info("修改学生信息完成 结果{}",student);
        return Result.success();
    }

    /**
     * 删除学生
     * @param ids
     * @return
     */
    @DeleteMapping("/{ids}")
    public Result delete(@PathVariable List<Integer> ids)
    {
        log.info("批量删除学生信息 {}", ids);
        for(Integer id:ids ) studentService.delete(id);
        log.info("批量删除学生信息完成");
        return Result.success();
    }

    /**
     * 违纪
     * @param id
     * @param score
     * @return
     */
    @PutMapping("/violation/{id}/{score}")
    public Result updateViolation(@PathVariable Integer id, @PathVariable Integer score)
    {
        log.info("学生违纪处理{}扣{}分",id,score);
        studentService.updateViolation(id, score);
        log.info("学生违纪处理完成");
        return Result.success();
    }

}
