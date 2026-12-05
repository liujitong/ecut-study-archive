package xyz.mlxkj.tlias.service.impl;

import com.github.pagehelper.Page;
import com.github.pagehelper.PageHelper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import xyz.mlxkj.tlias.mapper.ClazzMapper;
import xyz.mlxkj.tlias.mapper.StudentMapper;
import xyz.mlxkj.tlias.pojo.*;
import xyz.mlxkj.tlias.service.ClazzService;

import java.time.LocalDateTime;
import java.util.List;
@Service
public class ClazzServiceImpl  implements ClazzService {
    private static final org.slf4j.Logger log = org.slf4j.LoggerFactory.getLogger(ClazzServiceImpl.class);
    @Autowired
    private ClazzMapper clazzMapper;
    @Autowired
    private StudentMapper studentMapper;

    @Override
    public PageResult page(ClazzQueryParam clazzQueryParam) {
        //使用插件 分页插件 分页的事情交给插件  条件查询的事情 自己来做
        //1:通过分页插件设置分页参数
        PageHelper.startPage(clazzQueryParam.page(),clazzQueryParam.pageSize());//将分页的事情交给插件
        //2:我们来完成条件查询
        List<Clazz> clazzList = clazzMapper.list(clazzQueryParam);
        //3:获取分页结果 --将查询结果转换成一个 封装总条数 当前列表的对象 Page--底层是一个List集合
        Page<Clazz> page = (Page<Clazz>) clazzList;
        //4:将查询结果转换成一个对象  PageResult
        return new PageResult(page.getTotal(),page.getResult());
        // 我们其实想要的对象 PageResult  总条数,每页显示记录列表

    }

    @Override
    public void save(Clazz clazz) {
        log.info("新增班级：{}",clazz);
        clazz.setCreateTime(LocalDateTime.now());
        clazz.setUpdateTime(LocalDateTime.now());
        clazzMapper.insert(clazz);
    }


    @Override
    public Clazz getById(Integer id) {
        log.info("根据id查询班级：{}",id);
        Clazz clazz = clazzMapper.selectById(id);
        if (clazz == null){
            return null;
        }
        return clazz;
    }

    @Override
    public void update(Clazz clazz) {
        log.info("修改班级信息：{}",clazz);
        clazz.setUpdateTime(LocalDateTime.now());
        //更新班级信息
        clazzMapper.update(clazz);
    }

    @Override
    public Result delete(Integer id) {
//        首先查询学生表中是否关联此班级
        if(studentMapper.countByClazzId(id) > 0){
            return Result.error("对不起, 该班级下有学生, 不能直接删除");
        }
//
        clazzMapper.delete(id);
        return Result.success();
    }

    @Override
    public List<Clazz> list() {
        log.info("查询所有班级信息");
        //查询所有班级信息
        return  clazzMapper.list(null);
    }
}
