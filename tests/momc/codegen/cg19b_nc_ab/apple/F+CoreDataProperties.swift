//
//  F+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias FCoreDataPropertiesSet = NSSet

extension F {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<F> {
        return NSFetchRequest<F>(entityName: "F")
    }

    @NSManaged public var a: String?

}

extension F : Identifiable {

}
