package xyz.mlxkj.tlias.service;

import org.springframework.stereotype.Service;
import xyz.mlxkj.tlias.pojo.Dept;
import xyz.mlxkj.tlias.pojo.Result;

import java.util.List;


@Service
public interface DeptService {
    List<Dept> findAll();

    Result deleteById(Integer id);

    void add(Dept dept);

    Dept getById(Integer id);

    void update(Dept dept);
}