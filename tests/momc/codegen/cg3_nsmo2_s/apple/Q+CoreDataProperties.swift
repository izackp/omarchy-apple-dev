//
//  Q+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias QCoreDataPropertiesSet = NSSet

extension Q {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Q> {
        return NSFetchRequest<Q>(entityName: "Q")
    }

    @NSManaged public var b: NSManagedObject?

}

extension Q : Identifiable {

}
