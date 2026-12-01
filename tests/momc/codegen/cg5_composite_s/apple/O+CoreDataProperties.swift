//
//  O+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias OCoreDataPropertiesSet = NSSet

extension O {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<O> {
        return NSFetchRequest<O>(entityName: "O")
    }

    @NSManaged public var z: String?
    @NSManaged public var comp: [String: Any]?

}

extension O : Identifiable {

}
