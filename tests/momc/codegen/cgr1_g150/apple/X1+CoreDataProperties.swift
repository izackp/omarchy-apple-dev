//
//  X1+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias X1CoreDataPropertiesSet = NSSet

extension X1 {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<X1> {
        return NSFetchRequest<X1>(entityName: "X1")
    }

    @NSManaged public var ID: UUID?
    @NSManaged public var date: NSNumber?
    @NSManaged public var tags: NSNumber?
    @NSManaged public var beta: Date?
    @NSManaged public var delta6: B?

}
