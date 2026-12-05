package xyz.mlxkj.tlias.service.impl;

import org.springframework.beans.factory.annotation.Autowired;
import xyz.mlxkj.tlias.mapper.DeptMapper;
import xyz.mlxkj.tlias.mapper.EmpMapper;
import xyz.mlxkj.tlias.pojo.Dept;
import xyz.mlxkj.tlias.pojo.Result;
import xyz.mlxkj.tlias.service.DeptService;
import org.springframework.stereotype.Service;

import java.time.LocalDateTime;
import java.util.List;

@Service
public class DeptServiceImpl implements DeptService {
//  自动注入一个Mapper对象
    @Autowired
    private DeptMapper deptMapper;
    @Autowired
    private EmpMapper empMapper;
    @Override
    public List<Dept> findAll() {
        return deptMapper.findAll();
    }

    @Override
    public Result deleteById(Integer id) {
//        如果删除部门下面的员工有数据
        if(empMapper.countEmpByDeptId(id) > 0){
            return Result.error("对不起，当前部门下有员工，不能直接删除！");
        }
        deptMapper.deleteById(id);
        return Result.success("删除部门成功");
    }

    @Override
    public void add(Dept dept) {
        //补全基础属性
        dept.setCreateTime(LocalDateTime.now());
        dept.setUpdateTime(LocalDateTime.now());
        //保存部门
        deptMapper.insert(dept);
    }

    @Override
    public Dept getById(Integer id) {
        return deptMapper.getById(id);
    }

    @Override
    public void update(Dept dept) {
        //补全基础属性
        dept.setUpdateTime(LocalDateTime.now());
        //保存部门
        deptMapper.update(dept);
    }
}