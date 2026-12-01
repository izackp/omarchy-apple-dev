//
//  NSManagedObject+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias NSManagedObjectCoreDataPropertiesSet = NSSet

extension NSManagedObject {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<NSManagedObject> {
        return NSFetchRequest<NSManagedObject>(entityName: "Bar")
    }

    @NSManaged public var a: String?

}

extension NSManagedObject : Identifiable {

}
